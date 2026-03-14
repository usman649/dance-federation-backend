from apps.core.models import AboutUs, Management, History
from apps.core.api.v1.serializers.about_us import (
    AboutUsSerializer,
    ManagementSerializer,
    HistorySerializer,
    GoalSerializer,
)
from apps.users.models import (
    Student,
)
from apps.core.models import Club, Goal
from apps.tournament.models import Tournament


class AboutUsService:
    def __init__(self, request):
        self.request = request

    def get_about_us(self, *args, **kwargs):
        about = AboutUs.objects.first()
        serializer = AboutUsSerializer(
            about,
            context={"request": self.request},
        )
        return serializer.data


class ManagementService:
    def __init__(self, request):
        self.request = request

    def get_management(self, *args, **kwargs):
        management = Management.objects.all()
        serializer = ManagementSerializer(
            management,
            context={"request": self.request},
            many=True,
        )
        return serializer.data


class HistoryService:
    def __init__(self, request):
        self.request = request

    def get_history(self, *args, **kwargs):
        history = History.objects.all()
        serializer = HistorySerializer(
            history, many=True, context={"request": self.request}
        )
        return serializer.data


class StatisticsService:
    def __init__(self, request):
        self.request = request

    def get_statistics(self, *args, **kwargs):
        clubs = Club.objects.count()
        students = Student.objects.count()
        tournaments = Tournament.objects.count()
        return {"clubs": clubs, "students": students, "tournaments": tournaments}


class GoalService:
    def __init__(self, request):
        self.request = request

    def get_goals(self, *args, **kwargs):
        goals = Goal.objects.all()
        serializer = GoalSerializer(goals, many=True, context={"request": self.request})
        return serializer.data
