from rest_framework.views import APIView
from apps.core.api.v1.services.about_us import (
    AboutUsService,
    ManagementService,
    HistoryService,
    StatisticsService,
    GoalService,
)
from apps.core.swagger import auto_schema


class AboutUsAPIView(APIView):
    @auto_schema(
        services_map={200: AboutUsService},
        tags=["About Us"],
        operation_summary="About Us",
    )
    def get(self, request, *args, **kwargs):
        service = AboutUsService(request=request)
        about_us = service.get_about_us()
        return about_us


class ManagementAPIView(APIView):
    @auto_schema(
        services_map={200: ManagementService},
        tags=["About Us"],
        operation_description="Management list",
    )
    def get(self, request, *args, **kwargs):
        service = ManagementService(request=request)
        management = service.get_management()
        return management


class HistoryAPIView(APIView):
    @auto_schema(
        services_map={200: HistoryService},
        tags=["About Us"],
        operation_summary="History list",
    )
    def get(self, request, *args, **kwargs):
        service = HistoryService(request=request)
        history = service.get_history()
        return history


class StatisticsAPIView(APIView):
    @auto_schema(
        services_map={200: StatisticsService},
        tags=["About Us"],
        operation_summary="Statistics list",
    )
    def get(self, request, *args, **kwargs):
        service = StatisticsService(request=request)
        statistics = service.get_statistics()
        return statistics


class GoalAPIView(APIView):
    @auto_schema(
        services_map={200: GoalService},
        tags=["About Us"],
        operation_summary="Goal list",
    )
    def get(self, request, *args, **kwargs):
        service = GoalService(request=request)
        goals = service.get_goals()
        return goals
