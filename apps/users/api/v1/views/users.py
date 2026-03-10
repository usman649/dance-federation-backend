from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.users.api.v1.serializers.users import ContactMessageSerializer
from apps.users.api.v1.services.users import JudgeService, TeacherService, StudentService, ContactMessageService


class JudgeListAPIView(APIView):
    @swagger_auto_schema(
        tags=["Users"],
        operation_description="Judges list",
    )
    def get(self,request, *args, **kwargs):
        service = JudgeService(request=request)
        judges = service.get_judges_list()
        return Response(judges, status=status.HTTP_200_OK)

class JudgeDetailAPIView(APIView):
    @swagger_auto_schema(
        tags=["Users"],
        operation_description="Judges detail",
    )

    def get(self, request, *args, **kwargs):
        pk = kwargs.get("pk")
        service = JudgeService(request=request)
        judge = service.get_judge_detail(pk=pk)
        return Response(judge, status=status.HTTP_200_OK)

class TeacherListAPIView(APIView):
    @swagger_auto_schema(
        tags=["Users"],
        operation_description="Teacher list",
    )
    def get(self,request, *args, **kwargs):
        service = TeacherService(request=request)
        teachers = service.get_teachers_list()
        return Response(teachers, status=status.HTTP_200_OK)

class TeacherDetailAPIView(APIView):
    @swagger_auto_schema(
        tags=["Users"],
        operation_description="Teacher detail",
    )
    def get(self, request, *args, **kwargs):
        pk = kwargs.get("pk")
        service = TeacherService(request=request)
        teacher = service.get_teacher_detail(pk=pk)
        return Response(teacher, status=status.HTTP_200_OK)

class StudentListAPIView(APIView):
    @swagger_auto_schema(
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
                name="student_id",
                in_=openapi.IN_QUERY,
                description="filter student by student id",
                type=openapi.TYPE_INTEGER,
            ),
            openapi.Parameter(
                name="club",
                in_=openapi.IN_QUERY,
                description="filter student by club",
                type=openapi.TYPE_INTEGER,
            ),
            openapi.Parameter(
                name="status",
                in_=openapi.IN_QUERY,
                description="filter student by status",
                type=openapi.TYPE_STRING,
            ),
        ],
    )
    def get(self,request, *args, **kwargs):
        service = StudentService(request=request)
        students = service.get_students_list()
        return Response(students, status=status.HTTP_200_OK)

class StudentDetailAPIView(APIView):
    @swagger_auto_schema(
        tags=["Users"],
        operation_description="Student detail",
    )
    def get(self, request, *args, **kwargs):
        pk = kwargs.get("pk")
        service = StudentService(request=request)
        student = service.get_student_detail(pk=pk)
        return Response(student, status=status.HTTP_200_OK)


class ContactMessageAPIView(APIView):
    @swagger_auto_schema(
        tags=["Users"],
        operation_description="Contact message",
        request_body=ContactMessageSerializer,
    )
    def post(self,request, *args, **kwargs):
        service = ContactMessageService(request=request)
        message = service.create_message()
        return Response(message, status=status.HTTP_201_CREATED)

    @swagger_auto_schema(
        tags=["Users"],
        operation_description="Contact message",
    )
    def get(self,request, *args, **kwargs):
        service = ContactMessageService(request=request)
        message = service.get_contact()
        return Response(message, status=status.HTTP_201_CREATED)