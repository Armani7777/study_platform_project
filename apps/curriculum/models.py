from __future__ import annotations

from django.db import models

from apps.subjects.models import Subject
from apps.universities.models import EducationalProgram
from common.models import BaseModel


class Curriculum(BaseModel):
    educational_program = models.ForeignKey(
        EducationalProgram,
        on_delete=models.PROTECT,
        related_name="curricula",
    )
    name = models.CharField(
        max_length=50,
        help_text="Curriculum version label, e.g. 2024.",
    )
    valid_from = models.DateField()
    valid_to = models.DateField(null=True, blank=True)

    class Meta:
        db_table = "curriculum"
        ordering = ["educational_program__code", "-valid_from"]
        constraints = [
            models.UniqueConstraint(
                fields=["educational_program", "name"],
                name="uniq_curriculum_program_name",
            ),
            models.CheckConstraint(
                check=(
                    models.Q(valid_to__isnull=True)
                    | models.Q(valid_to__gte=models.F("valid_from"))
                ),
                name="chk_curriculum_valid_to_after_from",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.educational_program.code} / {self.name}"


class CurriculumSubject(BaseModel):
    class SubjectType(models.TextChoices):
        REQUIRED = "required", "Required"
        ELECTIVE = "elective", "Elective"

    curriculum = models.ForeignKey(
        Curriculum,
        on_delete=models.CASCADE,
        related_name="curriculum_subjects",
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.PROTECT,
        related_name="curriculum_subjects",
    )
    semester_number = models.PositiveSmallIntegerField()
    subject_type = models.CharField(
        max_length=10,
        choices=SubjectType.choices,
    )

    class Meta:
        db_table = "curriculum_subject"
        ordering = ["curriculum", "semester_number", "subject__code"]
        constraints = [
            models.UniqueConstraint(
                fields=["curriculum", "subject"],
                name="uniq_curriculum_subject",
            ),
        ]

    def __str__(self) -> str:
        return (
            f"{self.curriculum} / {self.subject.code} "
            f"(semester {self.semester_number})"
        )
