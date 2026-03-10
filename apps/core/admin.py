from apps.core.models import Announcement
from django.contrib import admin


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ["id", "link", "is_active"]
    list_filter = ["is_active"]
    search_fields = ["id", "link"]
