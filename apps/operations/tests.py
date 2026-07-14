from __future__ import annotations

from datetime import time

from django.core.exceptions import ValidationError
from django.test import TestCase

from apps.academic.models import AcademicYear, Semester
from apps.curriculum.models import Curriculum
from apps.groups.models import Enrollment, StudentGroup
from apps.operations import services
from apps.operations.exceptions import WorkflowConflict
from apps.schedule.models import Schedule
from apps.subjects.models import Subject, SubjectInstance
from apps.universities.models import EducationalProgram, Faculty, University
from apps.users.models import Student, Teacher, User


class AcademicOperationsWorkflowTests(TestCase):
    def setUp(self) -> None:
        self.university = University.objects.create(name="Test University", code="TU")
        self.faculty = Faculty.objects.create(
            university=self.university,
            name="Computer Science",
            code="CS",
        )
        self.program = EducationalProgram.objects.create(
            faculty=self.faculty,
            name="Software Engineering",
            code="SE",
        )
        self.curriculum = Curriculum.objects.create(
            educational_program=self.program,
            name="2024",
            valid_from="2024-09-01",
        )
        year = AcademicYear.objects.create(
            university=self.university,
            name="2025-2026",
            start_date="2025-09-01",
            end_date="2026-06-30",
        )
        self.semester = Semester.objects.create(
            academic_year=year,
            semester_type=Semester.SemesterType.FALL,
            start_date="2025-09-01",
            end_date="2026-01-15",
            order_number=1,
        )
        self.subject = Subject.objects.create(
            name="Databases",
            code="DB101",
            credit_hours=5,
        )
        teacher_user = User.objects.create_user(
            username="teacher1",
            email="teacher@tu.edu",
            password="pass",
            first_name="Ann",
            last_name="Teacher",
        )
        self.teacher = Teacher.objects.create(user=teacher_user, university=self.university)
        student_user = User.objects.create_user(
            username="student1",
            email="student@tu.edu",
            password="pass",
            first_name="Sam",
            last_name="Student",
        )
        self.student = Student.objects.create(user=student_user)

    def test_create_group_enroll_assign_and_schedule(self) -> None:
        group = services.create_academic_group(
            educational_program=self.program,
            curriculum=self.curriculum,
            name="SE-2501",
            admission_year=2025,
        )
        enrollment = services.enroll_student_into_group(
            student=self.student,
            student_group=group,
        )
        self.assertEqual(enrollment.status, Enrollment.Status.ACTIVE)

        assignment = services.assign_teacher_to_group(
            subject=self.subject,
            teacher=self.teacher,
            semester=self.semester,
            student_group=group,
        )
        self.assertIsInstance(assignment, SubjectInstance)

        slot = services.place_class_in_schedule(
            subject_instance=assignment,
            day_of_week=1,
            start_time=time(9, 0),
            end_time=time(10, 30),
            classroom="A-301",
        )
        self.assertEqual(slot.classroom, "A-301")

        with self.assertRaises(WorkflowConflict):
            services.place_class_in_schedule(
                subject_instance=assignment,
                day_of_week=1,
                start_time=time(9, 30),
                end_time=time(11, 0),
                classroom="A-301",
            )

    def test_cannot_double_enroll(self) -> None:
        group = services.create_academic_group(
            educational_program=self.program,
            curriculum=self.curriculum,
            name="SE-2501",
            admission_year=2025,
        )
        services.enroll_student_into_group(student=self.student, student_group=group)
        with self.assertRaises(ValidationError):
            services.enroll_student_into_group(student=self.student, student_group=group)
