from __future__ import annotations

from django.core.management.base import BaseCommand
from django.db import transaction

from apps.universities.models import University
from apps.users.models import Administrator, Student, Teacher, User


class Command(BaseCommand):
    help = "Seed demo administrator, teacher, and student accounts for Stage 1 auth."

    @transaction.atomic
    def handle(self, *args, **options):
        university, _ = University.objects.get_or_create(
            code="NTU",
            defaults={"name": "National Technical University"},
        )

        admin_user = self._ensure_user(
            email="admin@university.edu",
            username="admin",
            first_name="Alex",
            last_name="Admin",
            password="admin123",
            is_staff=True,
        )
        Administrator.objects.get_or_create(
            user=admin_user,
            defaults={"university": university},
        )

        system_admin = self._ensure_user(
            email="system@university.edu",
            username="system",
            first_name="Sys",
            last_name="Admin",
            password="admin123",
            is_staff=True,
            is_superuser=True,
        )
        Administrator.objects.get_or_create(
            user=system_admin,
            defaults={"university": None},
        )

        teacher_user = self._ensure_user(
            email="john.smith@uni.edu",
            username="teacher_john",
            first_name="John",
            last_name="Smith",
            password="teacher123",
        )
        Teacher.objects.get_or_create(
            user=teacher_user,
            defaults={"university": university},
        )

        student_user = self._ensure_user(
            email="amina@student.edu",
            username="student_amina",
            first_name="Amina",
            last_name="Kassym",
            password="student123",
        )
        Student.objects.get_or_create(user=student_user)

        self.stdout.write(self.style.SUCCESS("Demo accounts ready:"))
        self.stdout.write("  admin@university.edu / admin123     (administrator)")
        self.stdout.write("  system@university.edu / admin123    (system administrator)")
        self.stdout.write("  john.smith@uni.edu / teacher123     (teacher)")
        self.stdout.write("  amina@student.edu / student123      (student)")

    def _ensure_user(
        self,
        *,
        email: str,
        username: str,
        first_name: str,
        last_name: str,
        password: str,
        is_staff: bool = False,
        is_superuser: bool = False,
    ) -> User:
        user = User.objects.filter(email__iexact=email).first()
        if user is None:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name,
                is_staff=is_staff,
                is_superuser=is_superuser,
                status=User.Status.ACTIVE,
            )
            return user

        user.username = username
        user.first_name = first_name
        user.last_name = last_name
        user.is_staff = is_staff
        user.is_superuser = is_superuser
        user.status = User.Status.ACTIVE
        user.is_active = True
        user.set_password(password)
        user.save()
        return user
