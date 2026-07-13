from django.contrib import admin

from apps.academic.models import AcademicYear, Semester


class SemesterInline(admin.TabularInline):
    model = Semester
    extra = 0


@admin.register(AcademicYear)
class AcademicYearAdmin(admin.ModelAdmin):
    list_display = ("id", "university", "name", "start_date", "end_date")
    list_filter = ("university",)
    inlines = [SemesterInline]


@admin.register(Semester)
class SemesterAdmin(admin.ModelAdmin):
    list_display = ("id", "academic_year", "semester_type", "start_date", "end_date")
    list_filter = ("academic_year__university", "semester_type")
