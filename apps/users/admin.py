from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from apps.users.models import Administrator, Student, Teacher, User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ("email", "username", "first_name", "last_name", "status", "is_staff")
    list_filter = ("status", "is_staff", "is_active")
    search_fields = ("email", "username", "first_name", "last_name")
    ordering = ("email",)
    fieldsets = UserAdmin.fieldsets + (
        ("Profile", {"fields": ("avatar", "status")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Profile", {"fields": ("avatar", "status")}),
    )


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "user")
    search_fields = ("user__email", "user__first_name", "user__last_name")


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "university")
    list_filter = ("university",)
    search_fields = ("user__email", "user__first_name", "user__last_name")


@admin.register(Administrator)
class AdministratorAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "university")
    list_filter = ("university",)
    search_fields = ("user__email",)
