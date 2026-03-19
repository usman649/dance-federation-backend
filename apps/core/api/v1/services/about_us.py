from rest_framework import status

from apps.core.models import Management
from apps.core.api.v1.serializers.about_us import (
    ManagementSerializer,
    GoalSerializer,
    DocumentSerializer,
    ManagementDetailSerializer,
)
from apps.core.services import BaseResponse
from apps.users.models import (
    Student,
)
from apps.core.models import Club, Goal, Document
from apps.tournament.models import Tournament
from apps.core.exceptions import ObjectNotFoundException


class ManagementService(BaseResponse):
    response_serializer_class = ManagementSerializer

    def __init__(self, request):
        self.request = request

    def get_management(self, *args, **kwargs):
        management = Management.objects.all()
        serializer = ManagementSerializer(
            management,
            context={"request": self.request},
            many=True,
        ).data
        return self.get_response(serializer, status=status.HTTP_200_OK)

    def get_management_detail(self, pk, *args, **kwargs):
        management = Management.objects.filter(id=pk).first()
        if not management:
            raise ObjectNotFoundException()
        serializer = ManagementDetailSerializer(
            management, context={"request": self.request}
        ).data
        return self.get_response(serializer, status=status.HTTP_200_OK)


class StatisticsService(BaseResponse):
    def __init__(self, request):
        self.request = request

    def get_statistics(self, *args, **kwargs):
        clubs = Club.objects.count()
        students = Student.objects.count()
        tournaments = Tournament.objects.count()
        result = {"clubs": clubs, "students": students, "tournaments": tournaments}
        return self.get_response(result, status=status.HTTP_200_OK)


class GoalService(BaseResponse):
    response_serializer_class = GoalSerializer

    def __init__(self, request):
        self.request = request

    def get_goals(self, *args, **kwargs):
        goals = Goal.objects.all()
        serializer = GoalSerializer(
            goals, many=True, context={"request": self.request}
        ).data
        return self.get_response(serializer, status=status.HTTP_200_OK)


class DocumentService(BaseResponse):
    response_serializer_class = DocumentSerializer

    def __init__(self, request):
        self.request = request

    def get_documents(self, *args, **kwargs):
        documents = Document.objects.all()
        serializer = DocumentSerializer(
            documents, many=True, context={"request": self.request}
        ).data
        return self.get_response(serializer, status=status.HTTP_200_OK)
