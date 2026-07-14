from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from django.contrib.auth import authenticate
from rest_framework.exceptions import AuthenticationFailed, PermissionDenied

from apps.groups.models import Enrollment
from apps.users.models import Administrator, Student, Teacher, User
from apps.universities.models import University

Role = Literal["administrator", "teacher", "student"]


@dataclass(frozen=True)
class UserIdentity:
    user: User
    role: Role
    full_name: str
    university: University | None
    administrator_id: int | None = None
    teacher_id: int | None = None
    student_id: int | None = None

    @property
    def university_id(self) -> int | None:
        return self.university.id if self.university else None

    @property
    def university_name(self) -> str | None:
        if self.university is None:
            return None
        return self.university.code

    @property
    def is_system_admin(self) -> bool:
        return self.role == "administrator" and self.university_id is None

    def to_dict(self) -> dict:
        return {
            "id": self.user.id,
            "email": self.user.email,
            "fullName": self.full_name,
            "role": self.role,
            "universityId": self.university_id,
            "universityName": self.university_name,
            "administratorId": self.administrator_id,
            "teacherId": self.teacher_id,
            "studentId": self.student_id,
        }


def user_full_name(user: User) -> str:
    full = f"{user.first_name} {user.last_name}".strip()
    return full or user.email


def _student_university(student: Student) -> University | None:
    enrollment = (
        Enrollment.objects.select_related(
            "student_group__educational_program__faculty__university",
        )
        .filter(student=student, left_at__isnull=True)
        .first()
    )
    if not enrollment:
        return None
    return enrollment.student_group.educational_program.faculty.university


def resolve_identity(user: User) -> UserIdentity:
    if not user or not user.is_authenticated:
        raise AuthenticationFailed("Authentication required.")

    if user.status != User.Status.ACTIVE or not user.is_active:
        raise AuthenticationFailed("This account is inactive.")

    full_name = user_full_name(user)

    admin = Administrator.objects.filter(user=user).select_related("university").first()
    if admin:
        return UserIdentity(
            user=user,
            role="administrator",
            full_name=full_name,
            university=admin.university,
            administrator_id=admin.id,
        )

    teacher = Teacher.objects.filter(user=user).select_related("university").first()
    if teacher:
        return UserIdentity(
            user=user,
            role="teacher",
            full_name=full_name,
            university=teacher.university,
            teacher_id=teacher.id,
        )

    student = Student.objects.filter(user=user).first()
    if student:
        return UserIdentity(
            user=user,
            role="student",
            full_name=full_name,
            university=_student_university(student),
            student_id=student.id,
        )

    raise AuthenticationFailed("User has no academic role assigned.")


def authenticate_with_email(email: str, password: str) -> User:
    email = (email or "").strip().lower()
    if not email or not password:
        raise AuthenticationFailed("Email and password are required.")

    user = authenticate(username=email, password=password)
    if user is None:
        # Allow login when USERNAME_FIELD is email but username differs.
        try:
            candidate = User.objects.get(email__iexact=email)
        except User.DoesNotExist as exc:
            raise AuthenticationFailed("Invalid email or password.") from exc
        if not candidate.check_password(password):
            raise AuthenticationFailed("Invalid email or password.")
        user = candidate

    if user.status != User.Status.ACTIVE or not user.is_active:
        raise AuthenticationFailed("This account is inactive.")

    # Ensure role exists before issuing tokens.
    resolve_identity(user)
    return user


def require_roles(identity: UserIdentity, *roles: Role) -> None:
    if identity.role not in roles:
        raise PermissionDenied("You do not have permission to perform this action.")


def university_scope_ids(identity: UserIdentity) -> list[int] | None:
    """
    Return university IDs the user may access.
    None means unrestricted (system-wide administrator).
    """
    if identity.is_system_admin:
        return None
    if identity.university_id is None:
        return []
    return [identity.university_id]
