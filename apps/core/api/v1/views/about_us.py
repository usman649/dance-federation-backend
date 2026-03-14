from rest_framework.views import APIView
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from apps.core.api.v1.services.about_us import (
    AboutUsService,
    ManagementService,
    HistoryService,
    StatisticsService,
    GoalService,
)
from rest_framework import status


class AboutUsAPIView(APIView):
    @swagger_auto_schema(
        tags=["About Us"],
        operation_summary="About Us",
    )
    def get(self, request, *args, **kwargs):
        service = AboutUsService(request=request)
        about_us = service.get_about_us()
        return Response(about_us, status=status.HTTP_200_OK)


class ManagementAPIView(APIView):
    @swagger_auto_schema(
        tags=["About Us"],
        operation_description="Management list",
    )
    def get(self, request, *args, **kwargs):
        service = ManagementService(request=request)
        management = service.get_management()
        return Response(management, status=status.HTTP_200_OK)


class HistoryAPIView(APIView):
    @swagger_auto_schema(
        tags=["About Us"],
        operation_summary="History list",
    )
    def get(self, request, *args, **kwargs):
        service = HistoryService(request=request)
        history = service.get_history()
        return Response(history, status=status.HTTP_200_OK)


class StatisticsAPIView(APIView):
    @swagger_auto_schema(
        tags=["About Us"],
        operation_summary="Statistics list",
    )
    def get(self, request, *args, **kwargs):
        service = StatisticsService(request=request)
        statistics = service.get_statistics()
        return Response(statistics, status=status.HTTP_200_OK)


class GoalAPIView(APIView):
    @swagger_auto_schema(
        tags=["About Us"],
        operation_summary="Goal list",
    )
    def get(self, request, *args, **kwargs):
        service = GoalService(request=request)
        goals = service.get_goals()
        return Response(goals, status=status.HTTP_200_OK)
