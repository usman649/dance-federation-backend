from modeltranslation.translator import TranslationOptions, translator
from apps.news.models import News


class NewsTranslationOptions(TranslationOptions):
    fields = (
        "name",
        "description",
        "category",
    )


translator.register(News, NewsTranslationOptions)
