from rest_framework import status

from apps.core.models import Announcement
from apps.core.api.v1.serializers.announcements import AnnouncementSerializer
from apps.core.services import BaseResponse


class AnnouncementService(BaseResponse):
    response_serializer_class = AnnouncementSerializer

    def __init__(self, request):
        self.request = request

    def get_announcements(self, *args, **kwargs):
        announcements = Announcement.objects.all()
        serializer = AnnouncementSerializer(
            announcements, many=True, context={"request": self.request}
        ).data
        return self.get_response(serializer, status=status.HTTP_200_OK)
