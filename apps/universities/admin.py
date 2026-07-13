from django.contrib import admin

from apps.universities.models import EducationalProgram, Faculty, University


@admin.register(University)
class UniversityAdmin(admin.ModelAdmin):
    list_display = ("id", "code", "name")
    search_fields = ("code", "name")


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ("id", "university", "code", "name")
    list_filter = ("university",)
    search_fields = ("code", "name")


@admin.register(EducationalProgram)
class EducationalProgramAdmin(admin.ModelAdmin):
    list_display = ("id", "faculty", "code", "name")
    list_filter = ("faculty__university", "faculty")
    search_fields = ("code", "name")
