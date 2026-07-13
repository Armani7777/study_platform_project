from __future__ import annotations

from django.db import models

from apps.subjects.models import SubjectInstance
from apps.users.models import Student
from common.models import BaseModel


class Grade(BaseModel):
    student = models.ForeignKey(
        Student,
        on_delete=models.PROTECT,
        related_name="grades",
    )
    subject_instance = models.ForeignKey(
        SubjectInstance,
        on_delete=models.PROTECT,
        related_name="grades",
    )
    final_score = models.DecimalField(max_digits=5, decimal_places=2)
    letter_grade = models.CharField(max_length=5)

    class Meta:
        db_table = "grade"
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["student", "subject_instance"],
                name="uniq_grade_student_subject_instance",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.student} / {self.subject_instance}: {self.letter_grade}"
