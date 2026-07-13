from __future__ import annotations

from django.db import models

from apps.subjects.models import SubjectInstance
from common.models import BaseModel


class Schedule(BaseModel):
    class DayOfWeek(models.IntegerChoices):
        MONDAY = 1, "Monday"
        TUESDAY = 2, "Tuesday"
        WEDNESDAY = 3, "Wednesday"
        THURSDAY = 4, "Thursday"
        FRIDAY = 5, "Friday"
        SATURDAY = 6, "Saturday"
        SUNDAY = 7, "Sunday"

    subject_instance = models.ForeignKey(
        SubjectInstance,
        on_delete=models.CASCADE,
        related_name="schedules",
    )
    day_of_week = models.PositiveSmallIntegerField(choices=DayOfWeek.choices)
    start_time = models.TimeField()
    end_time = models.TimeField()
    classroom = models.CharField(max_length=100)

    class Meta:
        db_table = "schedule"
        ordering = ["day_of_week", "start_time"]
        constraints = [
            models.CheckConstraint(
                check=models.Q(end_time__gt=models.F("start_time")),
                name="chk_schedule_end_after_start",
            ),
        ]

    def __str__(self) -> str:
        return (
            f"{self.subject_instance} / "
            f"{self.get_day_of_week_display()} {self.start_time}-{self.end_time}"
        )
