from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.core.api.v1.services.announcements import AnnouncementService
from drf_yasg.utils import swagger_auto_schema


class AnnouncementAPIView(APIView):
    @swagger_auto_schema(
        tags=["Announcements"],
        operation_description="Announcements list",
    )
    def get(self, request, *args, **kwargs):
        service = AnnouncementService(request=request)
        announcements = service.get_announcements()
        return Response(announcements, status=status.HTTP_200_OK)
