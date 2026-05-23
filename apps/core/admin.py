# Register your models here.
from django.contrib import admin

from apps.core.models import (
    ContactMessage,
    Contact,
    Announcement,
    AboutUs,
    Management,
    History,
    Club,
    Club,
    Goal,
    Official,
    City,
)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ["id", "full_name", "email", "message"]
    search_fields = ["id", "full_name", "email", "message"]
    list_filter = ["created_at"]


@admin.register(Contact)
class Contact(admin.ModelAdmin):
    list_display = ["id", "email", "phone_number", "address"]


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ["id", "link", "is_active"]
    list_filter = ["is_active"]
    search_fields = ["id", "link"]


@admin.register(AboutUs)
class AboutUsAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "description")
    list_filter = ("id", "name", "description")
    search_fields = ("id", "name", "description")


@admin.register(Management)
class ManagementAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "job_title")
    list_filter = ("id", "name", "job_title")
    search_fields = ("id", "name", "job_title")


@admin.register(History)
class HistoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "description")
    list_filter = ("id", "name", "description")
    search_fields = ("id", "name", "description")


@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    list_filter = ("id", "name")


@admin.register(Goal)
class GoalAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    list_filter = ("id", "name")


@admin.register(Official)
class OfficialAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "phone_number", "email", "job_title")
    list_filter = ("id", "full_name", "phone_number", "email", "job_title")
    search_fields = ("id", "full_name", "phone_number", "email", "job_title")


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)
