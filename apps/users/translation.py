from modeltranslation.translator import TranslationOptions, translator
from apps.users.models import (
    Class,
    Judge,
    Teacher,
    Student,
)


class ClassTranslationOptions(TranslationOptions):
    fields = ("name",)


translator.register(Class, ClassTranslationOptions)


class JudgeTranslationOptions(TranslationOptions):
    fields = ("full_name", "referee_category")


translator.register(Judge, JudgeTranslationOptions)


class TeacherTranslationOptions(TranslationOptions):
    fields = ("full_name",)


translator.register(Teacher, TeacherTranslationOptions)


class StudentTranslationOptions(TranslationOptions):
    fields = ("full_name",)


translator.register(Student, StudentTranslationOptions)
