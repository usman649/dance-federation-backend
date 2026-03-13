from apps.core.exceptions import ObjectNotFoundException
from apps.users.api.v1.filters.users import StudentDetailFilter
from apps.users.api.v1.serializers.users import (
    JudgeSerializer,
    TeacherSerializer,
    StudentSerializer,
)
from apps.users.models import Judge, Teacher, Student


class JudgeService:
    def __init__(self, request):
        self.request = request

    def get_judges_list(self):
        judges = Judge.objects.all()

        serializer = JudgeSerializer(
            judges, many=True, context={"request": self.request}
        )
        return serializer.data

    def get_judge_detail(self, pk):
        judge = Judge.objects.filter(id=pk).first()
        if not judge:
            raise ObjectNotFoundException()
        serializer = JudgeSerializer(judge, context={"request": self.request})
        return serializer.data


class TeacherService:
    def __init__(self, request):
        self.request = request

    def get_teachers_list(self):
        teachers = Teacher.objects.all()
        serializer = TeacherSerializer(
            teachers, many=True, context={"request": self.request}
        )
        return serializer.data

    def get_teacher_detail(self, pk):
        teacher = Teacher.objects.filter(id=pk).first()
        if not teacher:
            raise ObjectNotFoundException()
        serializer = TeacherSerializer(teacher, context={"request": self.request})
        return serializer.data


class StudentService:
    def __init__(self, request):
        self.request = request

    def get_students_list(self):
        students = Student.objects.all()
        student = StudentDetailFilter(self.request.query_params, queryset=students).qs
        serializer = StudentSerializer(
            student, many=True, context={"request": self.request}
        )
        return serializer.data

    def get_student_detail(self, pk):
        student = Student.objects.filter(id=pk).first()
        if not student:
            raise ObjectNotFoundException()
        serializer = StudentSerializer(student, context={"request": self.request})
        return serializer.data
