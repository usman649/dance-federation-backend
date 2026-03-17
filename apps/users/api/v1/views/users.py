from datetime import datetime

from drf_yasg import openapi
from apps.core.swagger import auto_schema
from rest_framework.views import APIView
from apps.users.api.v1.services.users import (
    JudgeService,
    TeacherService,
    StudentService,
)
from apps.users.models import Judge, Teacher, Student


def get_current_judges_age():
    current_year = datetime.now().year
    years = (
        Judge.objects.values_list("birthdate__year", flat=True)
        .distinct()
        .order_by("-birthdate__year")
    )
    ages = []
    for year in years:
        ages.append(current_year - year)
    return ages


class JudgeListAPIView(APIView):
    @auto_schema(
        services_map={200: JudgeService},
        tags=["Users"],
        operation_description="Judges list",
        manual_parameters=[
            openapi.Parameter(
                name="full_name",
                in_=openapi.IN_QUERY,
                description="filter student by name",
                type=openapi.TYPE_STRING,
            ),
            openapi.Parameter(
                name="age",
                in_=openapi.IN_QUERY,
                description="filter student by student id",
                type=openapi.TYPE_INTEGER,
                enum=get_current_judges_age(),
            ),
        ],
    )
    def get(self, request, *args, **kwargs):
        service = JudgeService(request=request)
        judges = service.get_judges_list()
        return judges


class JudgeDetailAPIView(APIView):
    @auto_schema(
        services_map={200: JudgeService},
        tags=["Users"],
        operation_description="Judges detail",
    )
    def get(self, request, *args, **kwargs):
        pk = kwargs.get("pk")
        service = JudgeService(request=request)
        judge = service.get_judge_detail(pk=pk)
        return judge


def get_current_teachers_age():
    current_year = datetime.now().year
    years = (
        Teacher.objects.values_list("birthdate__year", flat=True)
        .distinct()
        .order_by("-birthdate__year")
    )
    ages = []
    for year in years:
        ages.append(current_year - year)
    return ages


class TeacherListAPIView(APIView):
    @auto_schema(
        services_map={200: TeacherService},
        tags=["Users"],
        operation_description="Teacher list",
        manual_parameters=[
            openapi.Parameter(
                name="full_name",
                in_=openapi.IN_QUERY,
                description="filter student by name",
                type=openapi.TYPE_STRING,
            ),
            openapi.Parameter(
                name="age",
                in_=openapi.IN_QUERY,
                description="filter student by student id",
                type=openapi.TYPE_INTEGER,
                enum=get_current_teachers_age(),
            ),
        ],
    )
    def get(self, request, *args, **kwargs):
        service = TeacherService(request=request)
        teachers = service.get_teachers_list()
        return teachers


class TeacherDetailAPIView(APIView):
    @auto_schema(
        services_map={200: TeacherService},
        tags=["Users"],
        operation_description="Teacher detail",
    )
    def get(self, request, *args, **kwargs):
        pk = kwargs.get("pk")
        service = TeacherService(request=request)
        teacher = service.get_teacher_detail(pk=pk)
        return teacher


def get_current_students_age():
    current_year = datetime.now().year
    years = (
        Student.objects.values_list("birthdate__year", flat=True)
        .distinct()
        .order_by("-birthdate__year")
    )
    ages = []
    for year in years:
        ages.append(current_year - year)
    return ages


class StudentListAPIView(APIView):
    @auto_schema(
        services_map={200: StudentService},
        tags=["Users"],
        operation_description="Student list",
        manual_parameters=[
            openapi.Parameter(
                name="full_name",
                in_=openapi.IN_QUERY,
                description="filter student by name",
                type=openapi.TYPE_STRING,
            ),
            openapi.Parameter(
                name="age",
                in_=openapi.IN_QUERY,
                description="filter student by student id",
                type=openapi.TYPE_INTEGER,
                enum=get_current_students_age(),
            ),
        ],
    )
    def get(self, request, *args, **kwargs):
        service = StudentService(request=request)
        students = service.get_students_list()
        return students


class StudentDetailAPIView(APIView):
    @auto_schema(
        services_map={200: StudentService},
        tags=["Users"],
        operation_description="Student detail",
    )
    def get(self, request, *args, **kwargs):
        pk = kwargs.get("pk")
        service = StudentService(request=request)
        student = service.get_student_detail(pk=pk)
        return student
