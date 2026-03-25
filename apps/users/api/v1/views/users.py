from drf_yasg import openapi
from apps.core.swagger import auto_schema
from rest_framework.views import APIView
from apps.users.api.v1.services.users import (
    JudgeService,
    TeacherService,
    StudentService,
)


class JudgeAgeListAPIView(APIView):
    @auto_schema(
        services_map={200: JudgeService},
        tags=["Users"],
        operation_description="Judge age",
    )
    def get(self, request, *args, **kwargs):
        service = JudgeService(request=request)
        judges = service.get_jadges_age()
        return judges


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


class TeacherAgeListAPIView(APIView):
    @auto_schema(
        services_map={200: JudgeService},
        tags=["Users"],
        operation_description="Judge age",
    )
    def get(self, request, *args, **kwargs):
        service = TeacherService(request=request)
        teachers = service.get_teachers_age()
        return teachers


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


class StudentAgeListAPIView(APIView):
    @auto_schema(
        services_map={200: JudgeService},
        tags=["Users"],
        operation_description="Judge age",
    )
    def get(self, request, *args, **kwargs):
        service = StudentService(request=request)
        students = service.get_students_age()
        return students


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
            ),
            openapi.Parameter(
                name="type",
                in_=openapi.IN_QUERY,
                description="filter student by student type",
                type=openapi.TYPE_STRING,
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
