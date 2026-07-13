from django.contrib import admin

from apps.groups.models import Enrollment, StudentGroup


class EnrollmentInline(admin.TabularInline):
    model = Enrollment
    extra = 0


@admin.register(StudentGroup)
class StudentGroupAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "educational_program", "curriculum", "admission_year")
    list_filter = ("educational_program", "admission_year")
    inlines = [EnrollmentInline]


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "student_group", "status", "enrolled_at", "left_at")
    list_filter = ("status",)
