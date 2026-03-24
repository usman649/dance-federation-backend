from modeltranslation.translator import TranslationOptions, translator
from apps.tournament.models import (
    Tournament,
    File,
)


class TournamentTranslationOptions(TranslationOptions):
    fields = ("rank", "name", "organizer", "сounting_commission")


translator.register(Tournament, TournamentTranslationOptions)


class FileTranslationOptions(TranslationOptions):
    fields = ("name",)


translator.register(File, FileTranslationOptions)
