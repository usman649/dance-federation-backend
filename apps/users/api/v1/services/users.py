from apps.core.exceptions import ObjectNotFoundException
from apps.users.api.v1.filters.users import StudentDetailFilter
from apps.users.api.v1.serializers.users import JudgeListSerializer, JudgeDetailSerializer, \
    TeacherListSerializer, TeacherDetailSerializer, StudentListSerializer, StudentDetailSerializer, \
    ContactMessageSerializer, ContactSerializer
from apps.users.models import Judge, Teacher, Student, Contact


class JudgeService:
    def __init__(self, request):
        self.request = request

    def get_judges_list(self):
        judges = Judge.objects.all()

        serializer = JudgeListSerializer(judges, many=True, context={'request': self.request})
        return serializer.data

    def get_judge_detail(self, pk):
        judge = Judge.objects.filter(id=pk).first()
        if not judge:
            raise ObjectNotFoundException()
        serializer = JudgeDetailSerializer(judge, context={'request': self.request})
        return serializer.data

class TeacherService:
    def __init__(self, request):
        self.request = request

    def get_teachers_list(self):
        teachers = Teacher.objects.all()
        serializer = TeacherListSerializer(teachers, many=True, context={'request': self.request})
        return serializer.data

    def get_teacher_detail(self, pk):
        teacher = Teacher.objects.filter(id=pk).first()
        if not teacher:
            raise ObjectNotFoundException()
        serializer = TeacherDetailSerializer(teacher, context={'request': self.request})
        return serializer.data

class StudentService:
    def __init__(self, request):
        self.request = request

    def get_students_list(self):
        students = Student.objects.all()
        student = StudentDetailFilter(
            self.request.query_params, queryset=students
        ).qs
        serializer = StudentListSerializer(student, many=True, context={'request': self.request})
        return serializer.data

    def get_student_detail(self, pk):
        student = Student.objects.filter(id=pk).first()
        if not student:
            raise ObjectNotFoundException()
        serializer = StudentDetailSerializer(student, context={'request': self.request})
        return serializer.data


class ContactMessageService:
    def __init__(self, request):
        self.request = request

    def create_message(self):
        serializer = ContactMessageSerializer(data=self.request.data)
        if serializer.is_valid():
            serializer.save()
        return serializer.data

    def get_contact(self):
        contact = Contact.objects.filter(main=True).first()
        serializer = ContactSerializer(contact, context={'request': self.request})
        return serializer.data