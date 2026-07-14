from __future__ import annotations

from datetime import datetime, time
from typing import Any

from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.models import Count, Q
from django.utils import timezone

from apps.academic.models import Semester
from apps.curriculum.models import Curriculum
from apps.groups.models import Enrollment, StudentGroup
from apps.schedule.models import Schedule
from apps.subjects.models import Subject, SubjectInstance
from apps.universities.models import EducationalProgram
from apps.users.models import Student, Teacher, User


DAY_LABELS = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday",
}


def user_display_name(user: User) -> str:
    full = f"{user.first_name} {user.last_name}".strip()
    return full or user.email


def times_overlap(start_a: time, end_a: time, start_b: time, end_b: time) -> bool:
    return start_a < end_b and start_b < end_a


# ---------------------------------------------------------------------------
# Create academic group
# ---------------------------------------------------------------------------

@transaction.atomic
def create_academic_group(
    *,
    educational_program: EducationalProgram,
    curriculum: Curriculum,
    name: str,
    admission_year: int,
) -> StudentGroup:
    group = StudentGroup(
        educational_program=educational_program,
        curriculum=curriculum,
        name=name.strip(),
        admission_year=admission_year,
    )
    group.full_clean()
    group.save()
    return group


# ---------------------------------------------------------------------------
# Enroll student into group
# ---------------------------------------------------------------------------

@transaction.atomic
def enroll_student_into_group(
    *,
    student: Student,
    student_group: StudentGroup,
    enrolled_at: datetime | None = None,
) -> Enrollment:
    if student.user.status != User.Status.ACTIVE:
        raise ValidationError({"studentId": "Cannot enroll an inactive student account."})

    latest = (
        student.enrollments.select_related("student_group")
        .order_by("-enrolled_at")
        .first()
    )
    if latest and latest.status == Enrollment.Status.EXPELLED:
        raise ValidationError(
            {"studentId": "Cannot enroll an expelled student. Restore academic status first."},
        )

    active = student.enrollments.filter(left_at__isnull=True).first()
    if active:
        raise ValidationError(
            {
                "studentId": (
                    f"Student is already enrolled in {active.student_group.name}. "
                    "Move them between groups instead of creating a second enrollment."
                ),
            },
        )

    enrollment = Enrollment(
        student=student,
        student_group=student_group,
        enrolled_at=enrolled_at or timezone.now(),
        left_at=None,
        status=Enrollment.Status.ACTIVE,
    )
    enrollment.full_clean()
    enrollment.save()
    return enrollment


@transaction.atomic
def move_student_between_groups(
    *,
    student: Student,
    target_group: StudentGroup,
) -> Enrollment:
    """Close the active enrollment and open a new one in the target group."""
    active = (
        student.enrollments.select_related("student_group")
        .filter(left_at__isnull=True)
        .first()
    )
    if not active:
        raise ValidationError({"studentId": "Student has no active enrollment to move."})
    if active.student_group_id == target_group.id:
        raise ValidationError({"groupId": "Student is already in this group."})
    if active.status == Enrollment.Status.EXPELLED:
        raise ValidationError({"studentId": "Cannot move an expelled student."})

    now = timezone.now()
    active.left_at = now
    active.status = Enrollment.Status.TRANSFERRED
    active.full_clean()
    active.save(update_fields=["left_at", "status", "updated_at"])

    return enroll_student_into_group(
        student=student,
        student_group=target_group,
        enrolled_at=now,
    )


# ---------------------------------------------------------------------------
# Assign teacher to subject for semester (creates SubjectInstance)
# ---------------------------------------------------------------------------

@transaction.atomic
def assign_teacher_to_group(
    *,
    subject: Subject,
    teacher: Teacher,
    semester: Semester,
    student_group: StudentGroup,
    reassign: bool = False,
) -> SubjectInstance:
    if teacher.user.status != User.Status.ACTIVE:
        raise ValidationError({"teacherId": "Cannot assign an inactive teacher account."})

    existing = (
        SubjectInstance.objects.select_related("teacher__user")
        .filter(
            subject=subject,
            semester=semester,
            student_group=student_group,
        )
        .first()
    )

    if existing:
        if existing.teacher_id == teacher.id:
            return existing
        if not reassign:
            raise ValidationError(
                {
                    "subjectId": (
                        f"{subject.code} is already assigned to "
                        f"{user_display_name(existing.teacher.user)} for "
                        f"{student_group.name} in this semester. "
                        "Set reassign=true to replace the teacher."
                    ),
                },
            )
        existing.teacher = teacher
        existing.full_clean()
        existing.save(update_fields=["teacher", "updated_at"])
        return existing

    instance = SubjectInstance(
        subject=subject,
        teacher=teacher,
        semester=semester,
        student_group=student_group,
    )
    instance.full_clean()
    instance.save()
    return instance


# ---------------------------------------------------------------------------
# Build schedule with conflict validation
# ---------------------------------------------------------------------------

def detect_schedule_conflicts(
    *,
    day_of_week: int,
    start_time: time,
    end_time: time,
    classroom: str,
    teacher_id: int,
    student_group_id: int,
    exclude_schedule_id: int | None = None,
) -> list[dict[str, Any]]:
    qs = Schedule.objects.select_related(
        "subject_instance__subject",
        "subject_instance__teacher__user",
        "subject_instance__student_group",
    ).filter(day_of_week=day_of_week)

    if exclude_schedule_id:
        qs = qs.exclude(pk=exclude_schedule_id)

    classroom_norm = classroom.strip()
    conflicts: list[dict[str, Any]] = []

    for slot in qs:
        if not times_overlap(start_time, end_time, slot.start_time, slot.end_time):
            continue

        instance = slot.subject_instance
        base = {
            "scheduleId": slot.id,
            "dayOfWeek": DAY_LABELS.get(slot.day_of_week, str(slot.day_of_week)),
            "time": f"{slot.start_time.strftime('%H:%M')}–{slot.end_time.strftime('%H:%M')}",
            "subjectName": instance.subject.name,
            "groupName": instance.student_group.name,
            "teacherName": user_display_name(instance.teacher.user),
            "classroom": slot.classroom,
        }

        if slot.classroom.strip().lower() == classroom_norm.lower():
            conflicts.append({**base, "type": "classroom", "message": f"Classroom {classroom_norm} is already occupied."})

        if instance.teacher_id == teacher_id:
            conflicts.append({**base, "type": "teacher", "message": "Teacher already has a class at this time."})

        if instance.student_group_id == student_group_id:
            conflicts.append({**base, "type": "group", "message": "Group already has a class at this time."})

    return conflicts


@transaction.atomic
def place_class_in_schedule(
    *,
    subject_instance: SubjectInstance,
    day_of_week: int,
    start_time: time,
    end_time: time,
    classroom: str,
) -> Schedule:
    if end_time <= start_time:
        raise ValidationError({"endTime": "End time must be after start time."})

    classroom = classroom.strip()
    if not classroom:
        raise ValidationError({"classroom": "Classroom is required."})

    conflicts = detect_schedule_conflicts(
        day_of_week=day_of_week,
        start_time=start_time,
        end_time=end_time,
        classroom=classroom,
        teacher_id=subject_instance.teacher_id,
        student_group_id=subject_instance.student_group_id,
    )
    if conflicts:
        from apps.operations.exceptions import WorkflowConflict

        raise WorkflowConflict(
            detail="Schedule conflicts detected. Resolve them before placing this class.",
            conflicts=conflicts,
        )

    slot = Schedule(
        subject_instance=subject_instance,
        day_of_week=day_of_week,
        start_time=start_time,
        end_time=end_time,
        classroom=classroom,
    )
    slot.full_clean()
    slot.save()
    return slot


# ---------------------------------------------------------------------------
# Serialization helpers (workflow DTOs)
# ---------------------------------------------------------------------------

def serialize_group(group: StudentGroup) -> dict[str, Any]:
    student_count = group.enrollments.filter(left_at__isnull=True).count()
    return {
        "id": group.id,
        "name": group.name,
        "educationalProgramId": group.educational_program_id,
        "programName": group.educational_program.name,
        "curriculumId": group.curriculum_id,
        "curriculumName": group.curriculum.name,
        "admissionYear": group.admission_year,
        "studentCount": student_count,
    }


def serialize_enrollment(enrollment: Enrollment) -> dict[str, Any]:
    student = enrollment.student
    return {
        "id": enrollment.id,
        "studentId": student.id,
        "studentName": user_display_name(student.user),
        "studentEmail": student.user.email,
        "groupId": enrollment.student_group_id,
        "groupName": enrollment.student_group.name,
        "status": enrollment.status,
        "enrolledAt": enrollment.enrolled_at.isoformat(),
    }


def serialize_assignment(instance: SubjectInstance) -> dict[str, Any]:
    return {
        "id": instance.id,
        "subjectId": instance.subject_id,
        "subjectCode": instance.subject.code,
        "subjectName": instance.subject.name,
        "teacherId": instance.teacher_id,
        "teacherName": user_display_name(instance.teacher.user),
        "semesterId": instance.semester_id,
        "semesterLabel": str(instance.semester),
        "groupId": instance.student_group_id,
        "groupName": instance.student_group.name,
        "scheduleCount": getattr(instance, "schedule_count", instance.schedules.count()),
    }


def serialize_schedule(slot: Schedule) -> dict[str, Any]:
    instance = slot.subject_instance
    return {
        "id": slot.id,
        "assignmentId": instance.id,
        "subjectName": instance.subject.name,
        "subjectCode": instance.subject.code,
        "groupName": instance.student_group.name,
        "teacherName": user_display_name(instance.teacher.user),
        "teacherId": instance.teacher_id,
        "groupId": instance.student_group_id,
        "semesterId": instance.semester_id,
        "dayOfWeek": DAY_LABELS.get(slot.day_of_week, str(slot.day_of_week)),
        "dayOfWeekNumber": slot.day_of_week,
        "startTime": slot.start_time.strftime("%H:%M"),
        "endTime": slot.end_time.strftime("%H:%M"),
        "time": f"{slot.start_time.strftime('%H:%M')}–{slot.end_time.strftime('%H:%M')}",
        "classroom": slot.classroom,
    }


# ---------------------------------------------------------------------------
# Dashboards
# ---------------------------------------------------------------------------

def build_administrator_dashboard() -> dict[str, Any]:
    today_weekday = timezone.localdate().isoweekday()

    stats = {
        "students": Student.objects.filter(user__status=User.Status.ACTIVE).count(),
        "teachers": Teacher.objects.filter(user__status=User.Status.ACTIVE).count(),
        "groups": StudentGroup.objects.count(),
        "teachingAssignments": SubjectInstance.objects.count(),
        "scheduledClasses": Schedule.objects.count(),
        "semesters": Semester.objects.count(),
        "subjects": Subject.objects.count(),
    }

    today_classes = [
        serialize_schedule(slot)
        for slot in Schedule.objects.select_related(
            "subject_instance__subject",
            "subject_instance__teacher__user",
            "subject_instance__student_group",
        )
        .filter(day_of_week=today_weekday)
        .order_by("start_time")[:12]
    ]

    groups = [
        serialize_group(g)
        for g in StudentGroup.objects.select_related(
            "educational_program",
            "curriculum",
        ).annotate(
            active_students=Count(
                "enrollments",
                filter=Q(enrollments__left_at__isnull=True),
            ),
        ).order_by("-created_at")[:8]
    ]

    assignments = [
        serialize_assignment(inst)
        for inst in SubjectInstance.objects.select_related(
            "subject",
            "teacher__user",
            "semester__academic_year",
            "student_group",
        )
        .annotate(schedule_count=Count("schedules"))
        .order_by("-created_at")[:8]
    ]

    recent_enrollments = [
        serialize_enrollment(e)
        for e in Enrollment.objects.select_related(
            "student__user",
            "student_group",
        ).order_by("-enrolled_at")[:8]
    ]

    return {
        "role": "administrator",
        "stats": stats,
        "todayClasses": today_classes,
        "recentGroups": groups,
        "recentAssignments": assignments,
        "recentEnrollments": recent_enrollments,
        "workload": _teacher_workload()[:8],
    }


def _teacher_workload() -> list[dict[str, Any]]:
    rows = (
        Teacher.objects.select_related("user", "university")
        .annotate(
            assignmentCount=Count("subject_instances", distinct=True),
            classCount=Count("subject_instances__schedules", distinct=True),
        )
        .order_by("-assignmentCount", "user__last_name")
    )
    return [
        {
            "teacherId": t.id,
            "teacherName": user_display_name(t.user),
            "universityName": t.university.code,
            "assignmentCount": t.assignmentCount,
            "classCount": t.classCount,
        }
        for t in rows
    ]


def build_teacher_dashboard(*, teacher: Teacher) -> dict[str, Any]:
    today_weekday = timezone.localdate().isoweekday()
    instances = SubjectInstance.objects.filter(teacher=teacher).select_related(
        "subject",
        "student_group",
        "semester__academic_year",
        "teacher__user",
    )

    today_classes = [
        serialize_schedule(slot)
        for slot in Schedule.objects.select_related(
            "subject_instance__subject",
            "subject_instance__teacher__user",
            "subject_instance__student_group",
        )
        .filter(subject_instance__teacher=teacher, day_of_week=today_weekday)
        .order_by("start_time")
    ]

    upcoming = [
        serialize_schedule(slot)
        for slot in Schedule.objects.select_related(
            "subject_instance__subject",
            "subject_instance__teacher__user",
            "subject_instance__student_group",
        )
        .filter(subject_instance__teacher=teacher)
        .order_by("day_of_week", "start_time")[:20]
    ]

    assigned_groups = []
    seen = set()
    for inst in instances:
        if inst.student_group_id in seen:
            continue
        seen.add(inst.student_group_id)
        assigned_groups.append(
            {
                "groupId": inst.student_group_id,
                "groupName": inst.student_group.name,
                "subjectName": inst.subject.name,
                "semesterLabel": str(inst.semester),
            },
        )

    return {
        "role": "teacher",
        "teacherName": user_display_name(teacher.user),
        "stats": {
            "assignedCourses": instances.count(),
            "assignedGroups": len(seen),
            "weeklyClasses": Schedule.objects.filter(subject_instance__teacher=teacher).count(),
            "todayClasses": len(today_classes),
        },
        "todayClasses": today_classes,
        "upcomingSchedule": upcoming,
        "assignedGroups": assigned_groups,
        "courses": [serialize_assignment(i) for i in instances.annotate(schedule_count=Count("schedules"))],
    }


def build_student_dashboard(*, student: Student) -> dict[str, Any]:
    today_weekday = timezone.localdate().isoweekday()
    active = (
        student.enrollments.select_related(
            "student_group__educational_program",
            "student_group__curriculum",
        )
        .filter(left_at__isnull=True)
        .first()
    )

    group_payload = None
    today_classes: list[dict[str, Any]] = []
    weekly_schedule: list[dict[str, Any]] = []
    current_subjects: list[dict[str, Any]] = []

    if active:
        group = active.student_group
        group_payload = {
            "groupId": group.id,
            "groupName": group.name,
            "programName": group.educational_program.name,
            "curriculumName": group.curriculum.name,
            "admissionYear": group.admission_year,
            "status": active.status,
        }

        instances = SubjectInstance.objects.filter(student_group=group).select_related(
            "subject",
            "teacher__user",
            "semester__academic_year",
            "student_group",
        )
        current_subjects = [serialize_assignment(i) for i in instances]

        today_classes = [
            serialize_schedule(slot)
            for slot in Schedule.objects.select_related(
                "subject_instance__subject",
                "subject_instance__teacher__user",
                "subject_instance__student_group",
            )
            .filter(subject_instance__student_group=group, day_of_week=today_weekday)
            .order_by("start_time")
        ]

        weekly_schedule = [
            serialize_schedule(slot)
            for slot in Schedule.objects.select_related(
                "subject_instance__subject",
                "subject_instance__teacher__user",
                "subject_instance__student_group",
            )
            .filter(subject_instance__student_group=group)
            .order_by("day_of_week", "start_time")
        ]

    return {
        "role": "student",
        "studentName": user_display_name(student.user),
        "enrollment": group_payload,
        "stats": {
            "todayClasses": len(today_classes),
            "currentSubjects": len(current_subjects),
            "weeklyClasses": len(weekly_schedule),
        },
        "todayClasses": today_classes,
        "weeklySchedule": weekly_schedule,
        "currentSubjects": current_subjects,
    }
