from modeltranslation.translator import TranslationOptions, translator
from apps.tournament.models import (
    Tournament,
    TournamentGroup,
    Category,
    Programm,
    Round,
    File,
)


class TournamentTranslationOptions(TranslationOptions):
    fields = ("rank", "name", "organizer", "сounting_commission")


translator.register(Tournament, TournamentTranslationOptions)


class TournamentGroupTranslationOptions(TranslationOptions):
    fields = ("name",)


translator.register(TournamentGroup, TournamentGroupTranslationOptions)


class CategoryTranslationOptions(TranslationOptions):
    fields = ("name",)


translator.register(Category, CategoryTranslationOptions)


class ProgrammTranslationOptions(TranslationOptions):
    fields = ("name",)


translator.register(Programm, ProgrammTranslationOptions)


class RoundTranslationOptions(TranslationOptions):
    fields = ("round_name", "dance")


translator.register(Round, RoundTranslationOptions)


class FileTranslationOptions(TranslationOptions):
    fields = ("name",)


translator.register(File, FileTranslationOptions)
