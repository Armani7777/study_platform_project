from django.contrib import admin

from apps.grades.models import Grade


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "subject_instance", "final_score", "letter_grade")
    list_filter = ("letter_grade",)
