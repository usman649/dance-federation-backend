from datetime import datetime

from rest_framework import status

from apps.core.exceptions import ObjectNotFoundException
from apps.core.services import BaseResponse
from apps.users.api.v1.filters.users import JudgeFilter, TeacherFilter, StudentFilter
from apps.users.api.v1.serializers.users import (
    JudgeSerializer,
    TeacherSerializer,
    StudentSerializer,
)
from apps.users.models import Judge, Teacher, Student


class JudgeService(BaseResponse):
    response_serializer_class = JudgeSerializer

    def __init__(self, request):
        self.request = request

    def get_judges_list(self, *args, **kwargs):
        request = self.request
        judge = Judge.objects.all()
        judges = JudgeFilter(request.query_params, queryset=judge).qs
        serializer = JudgeSerializer(
            judges, many=True, context={"request": request}
        ).data
        return self.get_paginated_response(
            serializer, request, status=status.HTTP_200_OK
        )

    def get_judge_detail(self, pk, *args, **kwargs):
        judge = Judge.objects.filter(id=pk).first()
        if not judge:
            raise ObjectNotFoundException()
        serializer = JudgeSerializer(judge, context={"request": self.request}).data
        return self.get_response(serializer, status=status.HTTP_200_OK)

    def get_jadges_age(self, *args, **kwargs):
        current_year = datetime.now().year
        years = (
            Judge.objects.values_list("birthdate__year", flat=True)
            .distinct()
            .order_by("-birthdate__year")
        )
        ages = []
        for year in years:
            ages.append(current_year - year)
        return self.get_response(ages)


class TeacherService(BaseResponse):
    response_serializer_class = TeacherSerializer

    def __init__(self, request):
        self.request = request

    def get_teachers_list(self, *args, **kwargs):
        request = self.request
        teacher = Teacher.objects.all()
        teachers = TeacherFilter(request.query_params, queryset=teacher).qs
        serializer = TeacherSerializer(
            teachers, many=True, context={"request": request}
        ).data
        return self.get_paginated_response(
            serializer, request, status=status.HTTP_200_OK
        )

    def get_teacher_detail(self, pk):
        teacher = Teacher.objects.filter(id=pk).first()
        if not teacher:
            raise ObjectNotFoundException()
        serializer = TeacherSerializer(teacher, context={"request": self.request}).data
        return self.get_response(serializer, status=status.HTTP_200_OK)

    def get_teachers_age(self, *args, **kwargs):
        current_year = datetime.now().year
        years = (
            Teacher.objects.values_list("birthdate__year", flat=True)
            .distinct()
            .order_by("-birthdate__year")
        )
        ages = []
        for year in years:
            ages.append(current_year - year)
        return self.get_response(ages)


class StudentService(BaseResponse):
    response_serializer_class = StudentSerializer

    def __init__(self, request):
        self.request = request

    def get_students_list(self, *args, **kwargs):
        request = self.request
        students = Student.objects.all()
        student = StudentFilter(self.request.query_params, queryset=students).qs
        serializer = StudentSerializer(
            student, many=True, context={"request": self.request}
        ).data
        return self.get_paginated_response(
            serializer, request, status=status.HTTP_200_OK
        )

    def get_student_detail(self, pk, *args, **kwargs):
        student = Student.objects.filter(id=pk).first()
        if not student:
            raise ObjectNotFoundException()
        serializer = StudentSerializer(student, context={"request": self.request}).data
        return self.get_response(serializer, status=status.HTTP_200_OK)

    def get_students_age(self, *args, **kwargs):
        current_year = datetime.now().year
        years = (
            Student.objects.values_list("birthdate__year", flat=True)
            .distinct()
            .order_by("-birthdate__year")
        )
        ages = []
        for year in years:
            ages.append(current_year - year)
        return self.get_response(ages)
