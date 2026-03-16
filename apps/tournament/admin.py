from django.contrib import admin
from apps.tournament.models import (
    Tournament,
    TournamentGroup,
    Category,
    Round,
    RoundResult,
    FinalResult,
    JudgePanel,
    City,
    Programm,
    File,
)


@admin.register(Tournament)
class TournamentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "date", "organizer")
    list_filter = ("date", "organizer")
    search_fields = ("name", "date", "organizer")


@admin.register(TournamentGroup)
class TournamentGroupAdmin(admin.ModelAdmin):
    list_display = ("id", "tournament", "name", "date", "category", "programm")
    list_filter = ("tournament", "category", "programm")
    search_fields = ("name", "date", "tournament", "category", "programm")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)
    list_filter = ("name",)


@admin.register(Round)
class RoundAdmin(admin.ModelAdmin):
    list_display = ("id", "round_name", "group")
    search_fields = ("round_name", "group")
    list_filter = (
        "round_name",
        "group",
    )


@admin.register(RoundResult)
class RoundResultAdmin(admin.ModelAdmin):
    list_display = ("id", "round", "dancer", "number", "place", "ratings", "sum")
    search_fields = ("round",)
    list_filter = ("round",)


@admin.register(FinalResult)
class FinalResultAdmin(admin.ModelAdmin):
    list_display = ("id", "group", "dancer", "place", "points")
    search_fields = ("group", "dancer")
    list_filter = ("group", "dancer")


@admin.register(JudgePanel)
class JudgePanelAdmin(admin.ModelAdmin):
    list_display = ("id", "judge", "tournament_group")
    list_filter = ("judge", "tournament_group")
    search_fields = ("judge", "tournament_group")


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Programm)
class ProgrammAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(File)
class FileAdmin(admin.ModelAdmin):
    list_display = ("id", "tournament", "file")
    list_filter = ("tournament", "file")
    search_fields = ("tournament", "file")
