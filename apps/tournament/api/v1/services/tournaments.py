from apps.tournament.models import File
from apps.core.services import BaseResponse
from apps.tournament.api.v1.serializers.tournaments import (
    FileSerializer,
)
from rest_framework import status


class TournamentResultService(BaseResponse):
    response_serializer_class = FileSerializer

    def __init__(self, request):
        self.request = request

    def get_tournaments_result(self, id):
        file = File.objects.filter(tournament_id=id)
        serializer = FileSerializer(
            file, many=True, context={"request": self.request}
        ).data
        return self.get_response(serializer, status=status.HTTP_200_OK)
