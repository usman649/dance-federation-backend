from rest_framework.views import APIView
from drf_yasg.utils import swagger_auto_schema

from apps.core.api.v1.services.clubs import ClubService


class ClubAPIView(APIView):
    @swagger_auto_schema(
        tags=["Clubs"],
        operation_description="Club List",
    )
    def get(self, request, *args, **kwargs):
        service = ClubService(request=request)
        data = service.get_clubs()
        return data
