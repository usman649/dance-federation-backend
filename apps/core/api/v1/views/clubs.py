from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema

from apps.core.api.v1.services.clubs import ClubListService


class ClubListAPIView(APIView):
    @swagger_auto_schema(
from apps.core.swagger import auto_schema
from apps.core.api.v1.services.clubs import ClubService


class ClubAPIView(APIView):
    @auto_schema(
        services_map={200: ClubService},
        tags=["Clubs"],
        operation_description="Club List",
    )
    def get(self, request, *args, **kwargs):
        service = ClubListService(request=request)
        data = service.get_club_list()
        return Response(data, status=status.HTTP_200_OK)
        service = ClubService(request=request)
        data = service.get_clubs()
        return data
