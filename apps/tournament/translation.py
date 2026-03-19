from modeltranslation.translator import TranslationOptions, translator
from apps.tournament.models import (
    Tournament,
    Category,
    Programm,
    File,
)


class TournamentTranslationOptions(TranslationOptions):
    fields = ("rank", "name", "organizer", "сounting_commission")


translator.register(Tournament, TournamentTranslationOptions)


class CategoryTranslationOptions(TranslationOptions):
    fields = ("name",)


translator.register(Category, CategoryTranslationOptions)


class ProgrammTranslationOptions(TranslationOptions):
    fields = ("name",)


translator.register(Programm, ProgrammTranslationOptions)


class FileTranslationOptions(TranslationOptions):
    fields = ("name",)


translator.register(File, FileTranslationOptions)
