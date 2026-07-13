from __future__ import annotations

from django.contrib.auth.models import AbstractUser
from django.db import models

from apps.universities.models import University
from common.models import BaseModel


class User(AbstractUser):
    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        INACTIVE = "inactive", "Inactive"

    email = models.EmailField(unique=True)
    avatar = models.URLField(blank=True)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.ACTIVE,
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    class Meta:
        db_table = "user"
        ordering = ["last_name", "first_name"]

    def __str__(self) -> str:
        return self.email


class Student(BaseModel):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="student_profile",
    )

    class Meta:
        db_table = "student"

    def __str__(self) -> str:
        return f"Student: {self.user.email}"


class Teacher(BaseModel):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="teacher_profile",
    )
    university = models.ForeignKey(
        University,
        on_delete=models.PROTECT,
        related_name="teachers",
    )

    class Meta:
        db_table = "teacher"

    def __str__(self) -> str:
        return f"Teacher: {self.user.email}"


class Administrator(BaseModel):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="administrator_profile",
    )
    university = models.ForeignKey(
        University,
        on_delete=models.PROTECT,
        related_name="administrators",
        null=True,
        blank=True,
        help_text="Null means system-wide administrator.",
    )

    class Meta:
        db_table = "administrator"

    def __str__(self) -> str:
        scope = self.university.code if self.university_id else "system"
        return f"Administrator ({scope}): {self.user.email}"
