from django.contrib import admin
from apps.tournament.models import (
    Tournament,
    Category,
    Programm,
    File,
)


@admin.register(Tournament)
class TournamentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "date", "organizer")
    list_filter = ("date", "organizer")
    search_fields = ("name", "date", "organizer")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)
    list_filter = ("name",)


@admin.register(Programm)
class ProgrammAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(File)
class FileAdmin(admin.ModelAdmin):
    list_display = ("id", "tournament", "file")
    list_filter = ("tournament", "file")
    search_fields = ("tournament", "file")
