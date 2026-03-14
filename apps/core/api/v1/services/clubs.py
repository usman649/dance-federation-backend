from apps.core.models import Club
from apps.core.api.v1.serializers.clubs import ClubListSerializer


class ClubListService:
    def __init__(self, request):
        self.request = request

    def get_club_list(self):
        clubs = Club.objects.all()
        serializer = ClubListSerializer(
            clubs, many=True, context={"request": self.request}
        )
        return serializer.data
