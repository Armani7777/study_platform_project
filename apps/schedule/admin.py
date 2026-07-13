from django.contrib import admin

from apps.schedule.models import Schedule


@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ("id", "subject_instance", "day_of_week", "start_time", "end_time", "classroom")
    list_filter = ("day_of_week",)
