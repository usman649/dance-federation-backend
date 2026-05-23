from rest_framework.views import APIView
from apps.core.api.v1.services.about_us import (
    ManagementService,
    StatisticsService,
    GoalService,
    DocumentService,
)
from apps.core.swagger import auto_schema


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


class DocumentAPIView(APIView):
    @auto_schema(
        services_map={200: DocumentService},
        tags=["About Us"],
        operation_summary="Document list",
    )
    def get(self, request, *args, **kwargs):
        service = DocumentService(request=request)
        documents = service.get_documents()
        return documents


class ManagementDetailAPIView(APIView):
    @auto_schema(
        services_map={200: ManagementService},
        tags=["About Us"],
        operation_summary="Management detail list",
    )
    def get(self, request, *args, **kwargs):
        service = ManagementService(request=request)
        management = service.get_management_detail(pk=kwargs.get("pk"))
        return management
