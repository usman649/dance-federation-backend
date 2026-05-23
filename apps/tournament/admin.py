from django.contrib import admin
from apps.tournament.models import (
    Tournament,
    File,
)


@admin.register(Tournament)
class TournamentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "date", "organizer")
    list_filter = ("date", "organizer")
    search_fields = ("name", "date", "organizer")


@admin.register(File)
class FileAdmin(admin.ModelAdmin):
    list_display = ("id", "tournament", "file")
    list_filter = ("tournament", "file")
    search_fields = ("tournament", "file")
