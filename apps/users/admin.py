from django.contrib import admin
from apps.users.models import (
    Judge,
    Teacher,
    Student,
    City,
    Branch,
    SocialMedia,
    Class,
    Club,
    Announcement,
)


@admin.register(Judge)
class JudgeAdmin(admin.ModelAdmin):
    list_display = ["id", "full_name", "city", "status"]
    search_fields = ["id", "full_name"]
    list_filter = ["city", "status"]


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ["id", "full_name", "city", "status"]
    search_fields = ["id", "full_name"]
    list_filter = ["city", "status"]


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ["id", "full_name", "city", "status"]
    search_fields = ["id", "full_name"]
    list_filter = ["city", "status", "gender", "club"]


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ["id", "name"]


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ["address", "phone_number"]
    search_fields = ["address", "phone_number"]


@admin.register(SocialMedia)
class SocialMediaAdmin(admin.ModelAdmin):
    list_display = ["name"]
    search_fields = ["name"]


@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ["id", "name"]
    search_fields = ["id", "name"]


@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ["id", "name"]
    search_fields = ["id", "name"]


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ["id", "link", "is_active"]
    list_filter = ["is_active"]
    search_fields = ["id", "link"]
