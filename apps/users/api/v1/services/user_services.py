from apps.users.api.v1.serializers.user_serializer import JudgeListSerializer, JudgeDetailSerializer, \
    TeacherListSerializer, TeacherDetailSerializer, StudentListSerializer, StudentDetailSerializer
from apps.users.models import Judge, Teacher, Student


class JudgeService:
    def __init__(self, request):
        self.request = request

    def get_judges_list(self):
        judges = Judge.objects.all()

        serializer = JudgeListSerializer(judges, many=True)
        return serializer.data

    def get_judge_detail(self, pk):
        judge = Judge.objects.get(id=pk)
        serializer = JudgeDetailSerializer(judge)
        return serializer.data

class TeacherService:
    def __init__(self, request):
        self.request = request

    def get_teachers_list(self):
        teachers = Teacher.objects.all()
        serializer = TeacherListSerializer(teachers, many=True)
        return serializer.data

    def get_teacher_detail(self, pk):
        teacher = Teacher.objects.get(pk=pk)
        serializer = TeacherDetailSerializer(teacher)
        return serializer.data

class StudentService:
    def __init__(self, request):
        self.request = request

    def get_students_list(self):
        students = Student.objects.all()
        serializer = StudentListSerializer(students, many=True)
        return serializer.data

    def get_student_detail(self, pk):
        student = Student.objects.get(pk=pk)
        serializer = StudentDetailSerializer(student)
        return serializer.data
