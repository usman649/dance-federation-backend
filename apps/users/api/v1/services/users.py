from rest_framework import status

from apps.core.exceptions import ObjectNotFoundException
from apps.core.services import BaseResponse
from apps.users.api.v1.filters.users import StudentDetailFilter
from apps.users.api.v1.serializers.users import (
    JudgeSerializer,
    TeacherSerializer,
    StudentSerializer,
)
from apps.users.models import Judge, Teacher, Student


class JudgeService(BaseResponse):
    def __init__(self, request):
        self.request = request

    def get_judges_list(self, *args, **kwargs):
        judges = Judge.objects.all()
        serializer = JudgeSerializer(
            judges, many=True, context={"request": self.request}
        ).data
        return self.get_paginated_response(
            serializer, **kwargs, status=status.HTTP_200_OK
        )

    def get_judge_detail(self, pk, *args, **kwargs):
        judge = Judge.objects.filter(id=pk).first()
        if not judge:
            raise ObjectNotFoundException()
        serializer = JudgeSerializer(judge, context={"request": self.request}).data
        return self.get_response(serializer, status=status.HTTP_200_OK)


class TeacherService(BaseResponse):
    def __init__(self, request):
        self.request = request

    def get_teachers_list(self, *args, **kwargs):
        teachers = Teacher.objects.all()
        serializer = TeacherSerializer(
            teachers, many=True, context={"request": self.request}
        ).data
        return self.get_paginated_response(
            serializer, **kwargs, status=status.HTTP_200_OK
        )

    def get_teacher_detail(self, pk):
        teacher = Teacher.objects.filter(id=pk).first()
        if not teacher:
            raise ObjectNotFoundException()
        serializer = TeacherSerializer(teacher, context={"request": self.request}).data
        return self.get_response(serializer, status=status.HTTP_200_OK)


class StudentService(BaseResponse):
    def __init__(self, request):
        self.request = request

    def get_students_list(self, *args, **kwargs):
        students = Student.objects.all()
        student = StudentDetailFilter(self.request.query_params, queryset=students).qs
        serializer = StudentSerializer(
            student, many=True, context={"request": self.request}
        ).data
        return self.get_paginated_response(
            serializer, **kwargs, status=status.HTTP_200_OK
        )

    def get_student_detail(self, pk, *args, **kwargs):
        student = Student.objects.filter(id=pk).first()
        if not student:
            raise ObjectNotFoundException()
        serializer = StudentSerializer(student, context={"request": self.request}).data
        return self.get_response(serializer, status=status.HTTP_200_OK)
