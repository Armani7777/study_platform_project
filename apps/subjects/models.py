from __future__ import annotations

from django.db import models

from common.models import BaseModel


class Subject(BaseModel):
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    credit_hours = models.PositiveSmallIntegerField()

    class Meta:
        db_table = "subject"
        ordering = ["code"]

    def __str__(self) -> str:
        return f"{self.code} — {self.name}"


class SubjectInstance(BaseModel):
    subject = models.ForeignKey(
        Subject,
        on_delete=models.PROTECT,
        related_name="instances",
    )
    teacher = models.ForeignKey(
        "users.Teacher",
        on_delete=models.PROTECT,
        related_name="subject_instances",
    )
    semester = models.ForeignKey(
        "academic.Semester",
        on_delete=models.PROTECT,
        related_name="subject_instances",
    )
    student_group = models.ForeignKey(
        "groups.StudentGroup",
        on_delete=models.PROTECT,
        related_name="subject_instances",
    )

    class Meta:
        db_table = "subject_instance"
        ordering = ["semester__academic_year__start_date", "subject__code"]
        constraints = [
            models.UniqueConstraint(
                fields=["subject", "teacher", "semester", "student_group"],
                name="uniq_subject_instance_context",
            ),
        ]

    def __str__(self) -> str:
        return (
            f"{self.subject.code} / {self.student_group.name} / "
            f"{self.semester}"
        )
