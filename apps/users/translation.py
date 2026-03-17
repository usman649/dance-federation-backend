from modeltranslation.translator import TranslationOptions, translator
from apps.users.models import (
    Class,
    SocialMedia,
    Branch,
    Judge,
    Teacher,
    Student,
)


class ClassTranslationOptions(TranslationOptions):
    fields = ("name",)


translator.register(Class, ClassTranslationOptions)


class SocialMediaTranslationOptions(TranslationOptions):
    fields = ("name",)


translator.register(SocialMedia, SocialMediaTranslationOptions)


class BranchTranslationOptions(TranslationOptions):
    fields = ("address",)


translator.register(Branch, BranchTranslationOptions)


class JudgeTranslationOptions(TranslationOptions):
    fields = ("full_name", "referee_category")


translator.register(Judge, JudgeTranslationOptions)


class TeacherTranslationOptions(TranslationOptions):
    fields = ("full_name",)


translator.register(Teacher, TeacherTranslationOptions)


class StudentTranslationOptions(TranslationOptions):
    fields = ("full_name",)


translator.register(Student, StudentTranslationOptions)
