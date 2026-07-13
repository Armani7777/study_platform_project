from __future__ import annotations

from django.db import models

from apps.universities.models import University
from common.models import BaseModel


class AcademicYear(BaseModel):
    university = models.ForeignKey(
        University,
        on_delete=models.PROTECT,
        related_name="academic_years",
    )
    name = models.CharField(max_length=50)
    start_date = models.DateField()
    end_date = models.DateField()

    class Meta:
        db_table = "academic_year"
        ordering = ["-start_date"]
        constraints = [
            models.UniqueConstraint(
                fields=["university", "name"],
                name="uniq_academic_year_university_name",
            ),
            models.CheckConstraint(
                check=models.Q(end_date__gt=models.F("start_date")),
                name="chk_academic_year_end_after_start",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.university.code} / {self.name}"


class Semester(BaseModel):
    class SemesterType(models.TextChoices):
        FALL = "fall", "Fall"
        SPRING = "spring", "Spring"

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.PROTECT,
        related_name="semesters",
    )
    semester_type = models.CharField(
        max_length=10,
        choices=SemesterType.choices,
    )
    start_date = models.DateField()
    end_date = models.DateField()
    order_number = models.PositiveSmallIntegerField(
        help_text="Ordering within the academic year (e.g. 1 = Fall, 2 = Spring).",
    )

    class Meta:
        db_table = "semester"
        ordering = ["academic_year__start_date", "order_number"]
        constraints = [
            models.UniqueConstraint(
                fields=["academic_year", "semester_type"],
                name="uniq_semester_academic_year_type",
            ),
            models.CheckConstraint(
                check=models.Q(end_date__gt=models.F("start_date")),
                name="chk_semester_end_after_start",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.academic_year.name} / {self.get_semester_type_display()}"
