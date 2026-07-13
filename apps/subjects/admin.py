from django.contrib import admin

from apps.subjects.models import Subject, SubjectInstance


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("id", "code", "name", "credit_hours")
    search_fields = ("code", "name")


@admin.register(SubjectInstance)
class SubjectInstanceAdmin(admin.ModelAdmin):
    list_display = ("id", "subject", "teacher", "semester", "student_group")
    list_filter = ("semester__academic_year__university", "student_group")
