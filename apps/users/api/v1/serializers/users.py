from rest_framework import serializers
from apps.users.models import Judge, Teacher, Student, City
from apps.core.api.v1.serializers.clubs import ClubListSerializer
from apps.users.models import Judge, Teacher, Student
from apps.core.models import City
from apps.core.api.v1.serializers.clubs import ClubSerializer


class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ("id", "name")


class JudgeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Judge
        fields = (
            "id",
            "full_name",
            "image",
            "referee_category",
            "birthdate",
            "license_date",
        )


class TeacherSerializer(serializers.ModelSerializer):
    club = ClubSerializer(read_only=True)

    class Meta:
        model = Teacher
        fields = ("id", "full_name", "image", "birthdate", "club", "license_date")


class StudentSerializer(serializers.ModelSerializer):
    teacher = TeacherSerializer(read_only=True)
    club = ClubSerializer(read_only=True)
    city = ClubSerializer(read_only=True)

    class Meta:
        model = Student
        fields = (
            "id",
            "full_name",
            "image",
            "birthdate",
            "club",
            "classes",
            "teacher",
            "city",
        )
