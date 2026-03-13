from apps.core.api.v1.serializers.clubs import ClubSerializer
from apps.users.models import Club


class ClubService:
    def __init__(self, request):
        self.request = request

    def get_club_list(self):
        clubs = Club.objects.all()
        serializer = ClubSerializer(clubs, many=True, context={"request": self.request})
        return serializer.data


