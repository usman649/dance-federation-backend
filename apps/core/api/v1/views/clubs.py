from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_yasg.utils import swagger_auto_schema

from apps.core.api.v1.services.clubs import ClubListService


class ClubListAPIView(APIView):
    @swagger_auto_schema(
        tags=["About Us"],
        operation_description="Club list",
    )
    def get(self, request, *args, **kwargs):
        service = ClubListService(request=request)
        clubs = service.get_clubs_list()
        return Response(clubs, status=status.HTTP_200_OK)
