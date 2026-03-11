from apps.core.models import Announcement
from apps.core.api.v1.serializers.announcements import AnnouncementSerializer


class AnnouncementService:
    def __init__(self, request):
        self.request = request

    def get_announcements(self, *args, **kwargs):
        announcements = Announcement.objects.all()
        serializer = AnnouncementSerializer(
            announcements, many=True, context={"request": self.request}
        )
        return serializer.data
