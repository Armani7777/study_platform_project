from __future__ import annotations

from django.db import models

from common.models import BaseModel


class University(BaseModel):
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=50, unique=True)

    class Meta:
        db_table = "university"
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class Faculty(BaseModel):
    university = models.ForeignKey(
        University,
        on_delete=models.PROTECT,
        related_name="faculties",
    )
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=50)

    class Meta:
        db_table = "faculty"
        ordering = ["university__name", "name"]
        constraints = [
            models.UniqueConstraint(
                fields=["university", "code"],
                name="uniq_faculty_university_code",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.university.code} / {self.name}"


class EducationalProgram(BaseModel):
    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.PROTECT,
        related_name="educational_programs",
    )
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=50)

    class Meta:
        db_table = "educational_program"
        ordering = ["faculty__university__name", "name"]
        constraints = [
            models.UniqueConstraint(
                fields=["faculty", "code"],
                name="uniq_educational_program_faculty_code",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.code} — {self.name}"
