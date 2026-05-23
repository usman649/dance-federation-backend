from rest_framework.views import APIView
from apps.core.api.v1.services.announcements import AnnouncementService
from apps.core.swagger import auto_schema


class AnnouncementAPIView(APIView):
    @auto_schema(
        services_map={200: AnnouncementService},
        tags=["Announcements"],
        operation_description="Announcements list",
    )
    def get(self, request, *args, **kwargs):
        service = AnnouncementService(request=request)
        announcements = service.get_announcements()
        return announcements
