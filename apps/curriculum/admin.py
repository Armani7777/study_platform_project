from django.contrib import admin

from apps.curriculum.models import Curriculum, CurriculumSubject


class CurriculumSubjectInline(admin.TabularInline):
    model = CurriculumSubject
    extra = 0


@admin.register(Curriculum)
class CurriculumAdmin(admin.ModelAdmin):
    list_display = ("id", "educational_program", "name", "valid_from", "valid_to")
    list_filter = ("educational_program__faculty__university",)
    inlines = [CurriculumSubjectInline]


@admin.register(CurriculumSubject)
class CurriculumSubjectAdmin(admin.ModelAdmin):
    list_display = ("id", "curriculum", "subject", "semester_number", "subject_type")
    list_filter = ("subject_type",)
