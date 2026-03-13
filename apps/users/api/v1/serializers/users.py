from rest_framework import serializers
from apps.users.models import Judge, Teacher, Student, Club, City
from apps.core.api.v1.serializers.about_us import ManagementSerializer


class ClubListSerializer(serializers.ModelSerializer):
    management = ManagementSerializer(read_only=True)

    class Meta:
        model = Club
        fields = (
            "id",
            "name",
            "address",
            "image",
            "phone_number",
            "instagram",
            "management",
        )


class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ("id", "name")


class JudgeListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Judge
        fields = ("id", "full_name", "image", "referee_category", "status")


class TeacherListSerializer(serializers.ModelSerializer):
    club = ClubListSerializer(read_only=True)

    class Meta:
        model = Teacher
        fields = ("id", "full_name", "image", "birthdate", "club", "status")


class StudentListSerializer(serializers.ModelSerializer):
    club = ClubListSerializer(read_only=True)

    class Meta:
        model = Student
        fields = ("id", "full_name", "image", "birthdate", "club", "status")


class JudgeDetailSerializer(serializers.ModelSerializer):
    city = CityListSerializer(read_only=True)

    class Meta:
        model = Judge
        fields = (
            "id",
            "full_name",
            "image",
            "referee_category",
            "status",
            "birthdate",
            "position",
            "city",
        )


class TeacherDetailSerializer(serializers.ModelSerializer):
    club = ClubListSerializer(read_only=True)
    city = CityListSerializer(read_only=True)

    class Meta:
        model = Teacher
        fields = ("id", "full_name", "image", "birthdate", "club", "status", "city")


class StudentDetailSerializer(serializers.ModelSerializer):
    teacher = TeacherListSerializer(read_only=True)
    club = ClubListSerializer(read_only=True)
    city = CityListSerializer(read_only=True)

    class Meta:
        model = Student
        fields = (
            "id",
            "full_name",
            "image",
            "birthdate",
            "club",
            "status",
            "gender",
            "classes",
            "teacher",
            "city",
            "points",
        )
