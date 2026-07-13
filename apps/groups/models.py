from __future__ import annotations

from django.core.exceptions import ValidationError
from django.db import models

from apps.curriculum.models import Curriculum
from apps.universities.models import EducationalProgram
from common.models import BaseModel


class StudentGroup(BaseModel):
    educational_program = models.ForeignKey(
        EducationalProgram,
        on_delete=models.PROTECT,
        related_name="student_groups",
    )
    curriculum = models.ForeignKey(
        Curriculum,
        on_delete=models.PROTECT,
        related_name="student_groups",
        help_text="Curriculum version active when the group was admitted.",
    )
    name = models.CharField(max_length=50)
    admission_year = models.PositiveSmallIntegerField()

    class Meta:
        db_table = "student_group"
        ordering = ["educational_program__code", "name"]
        constraints = [
            models.UniqueConstraint(
                fields=["educational_program", "name"],
                name="uniq_student_group_program_name",
            ),
        ]

    def __str__(self) -> str:
        return self.name

    def clean(self) -> None:
        super().clean()
        if self.curriculum_id and self.educational_program_id:
            if self.curriculum.educational_program_id != self.educational_program_id:
                raise ValidationError(
                    {
                        "curriculum": (
                            "Curriculum must belong to the selected educational program."
                        ),
                    },
                )


class Enrollment(BaseModel):
    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        TRANSFERRED = "transferred", "Transferred"
        EXPELLED = "expelled", "Expelled"
        GRADUATED = "graduated", "Graduated"

    student = models.ForeignKey(
        "users.Student",
        on_delete=models.PROTECT,
        related_name="enrollments",
    )
    student_group = models.ForeignKey(
        StudentGroup,
        on_delete=models.PROTECT,
        related_name="enrollments",
    )
    enrolled_at = models.DateTimeField()
    left_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(
        max_length=15,
        choices=Status.choices,
    )

    class Meta:
        db_table = "enrollment"
        ordering = ["-enrolled_at"]
        constraints = [
            models.CheckConstraint(
                check=(
                    models.Q(left_at__isnull=True)
                    | models.Q(left_at__gte=models.F("enrolled_at"))
                ),
                name="chk_enrollment_left_after_enrolled",
            ),
            models.UniqueConstraint(
                fields=["student"],
                condition=models.Q(left_at__isnull=True),
                name="uniq_enrollment_one_active_per_student",
            ),
        ]

    @property
    def is_current(self) -> bool:
        return self.left_at is None

    def __str__(self) -> str:
        return f"{self.student} -> {self.student_group} ({self.status})"
