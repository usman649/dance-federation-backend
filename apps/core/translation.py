from modeltranslation.translator import TranslationOptions, translator
from apps.core.models import Contact, AboutUs, Management, Club, Goal, Official, City


class ContactTranslationOptions(TranslationOptions):
    fields = ("address",)


translator.register(Contact, ContactTranslationOptions)


class AboutUsTranslationOptions(TranslationOptions):
    fields = (
        "name",
        "description",
    )


translator.register(AboutUs, AboutUsTranslationOptions)


class ManagementTranslationOptions(TranslationOptions):
    fields = (
        "name",
        "job_title",
    )


translator.register(Management, ManagementTranslationOptions)


class ClubTranslationOptions(TranslationOptions):
    fields = (
        "name",
        "address",
    )


translator.register(Club, ClubTranslationOptions)


class GoalTranslationOptions(TranslationOptions):
    fields = (
        "name",
        "description",
    )


translator.register(Goal, GoalTranslationOptions)


class OfficialTranslationOptions(TranslationOptions):
    fields = (
        "full_name",
        "job_title",
    )


translator.register(Official, OfficialTranslationOptions)


class CityTranslationOptions(TranslationOptions):
    fields = ("name",)


translator.register(City, CityTranslationOptions)
