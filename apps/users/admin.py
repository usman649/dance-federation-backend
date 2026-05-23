from django.contrib import admin
from apps.users.models import (
    Judge,
    Teacher,
    Student,
    Class,
)


@admin.register(Judge)
class JudgeAdmin(admin.ModelAdmin):
    list_display = ["id", "full_name"]
    search_fields = ["id", "full_name"]


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ["id", "full_name"]
    search_fields = ["id", "full_name"]


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ["id", "full_name", "city"]
    search_fields = ["id", "full_name"]
    list_filter = ["city", "club"]


@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ["id", "name"]
    search_fields = ["id", "name"]
