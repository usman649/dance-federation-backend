from apps.core.exceptions import ObjectNotFoundException
from apps.tournament.models import Round, Tournament, TournamentGroup, File
from apps.core.services import BaseResponse
from apps.tournament.api.v1.serializers.tournaments import (
    TournamentDetailSerializer,
    TournamentListSerializer,
    TournamentGroupDetailSerializer,
    RoundDetailSerializer,
    FileSerializer,
)
from rest_framework import status


class TournamentService(BaseResponse):
    response_serializer_class = TournamentDetailSerializer

    def __init__(self, request):
        self.request = request

    def get_tournaments(self):
        tournaments = Tournament.objects.all()
        serializer = TournamentListSerializer(
            tournaments, many=True, context={"request": self.request}
        ).data
        return self.get_response(serializer, status=status.HTTP_200_OK)

    def get_tournamnet(self, id):
        tournament = Tournament.objects.filter(id=id).first()
        if not tournament:
            raise ObjectNotFoundException("Tournament not found")

        serializer = TournamentDetailSerializer(
            tournament, context={"request": self.request}
        ).data
        return self.get_response(serializer, status=status.HTTP_200_OK)


class TournamentGroupService(BaseResponse):
    response_serializer_class = TournamentGroupDetailSerializer

    def __init__(self, request):
        self.request = request

    def get_tournamnet_group(self, id):
        group = TournamentGroup.objects.filter(id=id).first()
        if not group:
            raise ObjectNotFoundException("Tournament group not found")

        serializer = TournamentGroupDetailSerializer(
            group, context={"request": self.request}
        ).data
        return self.get_response(serializer, status=status.HTTP_200_OK)


class RoundService(BaseResponse):
    response_serializer_class = RoundDetailSerializer

    def __init__(self, request):
        self.request = request

    def get_round(self, id):
        round = Round.objects.filter(id=id).first()
        if not round:
            raise ObjectNotFoundException("Round group not found")

        serializer = RoundDetailSerializer(
            round, context={"request": self.request}
        ).data
        return self.get_response(serializer, status=status.HTTP_200_OK)


class TournamentResultService(BaseResponse):
    response_serializer_class = TournamentDetailSerializer

    def __init__(self, request):
        self.request = request

    def get_tournaments_result(self, id):
        file = File.objects.filter(tournament_id=id)
        if not file:
            raise ObjectNotFoundException()
        serializer = FileSerializer(
            file, many=True, context={"request": self.request}
        ).data
        return self.get_response(serializer, status=status.HTTP_200_OK)
