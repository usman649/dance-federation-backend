from apps.core.exceptions import ObjectNotFoundException
from apps.tournament.models import Round, Tournament, TournamentGroup
from apps.tournament.api.v1.serializers.tournaments import (
    TournamentDetailSerializer,
    TournamentListSerializer,
    TournamentGroupDetailSerializer,
    RoundDetailSerializer,
)


class TournamentService:
    def __init__(self, request):
        self.request = request

    def get_tournaments(self):
        tournaments = Tournament.objects.all()
        serializer = TournamentListSerializer(
            tournaments, many=True, context={"request": self.request}
        )
        return serializer.data

    def get_tournamnet(self, id):
        tournament = Tournament.objects.filter(id=id).first()
        if not tournament:
            raise ObjectNotFoundException("Tournament not found")

        serializer = TournamentDetailSerializer(
            tournament, context={"request": self.request}
        )
        return serializer.data


class TournamentGroupService:
    def __init__(self, request):
        self.request = request

    def get_tournamnet_group(self, id):
        group = TournamentGroup.objects.filter(id=id).first()
        if not group:
            raise ObjectNotFoundException("Tournament group not found")

        serializer = TournamentGroupDetailSerializer(
            group, context={"request": self.request}
        )
        return serializer.data


class RoundService:
    def __init__(self, request):
        self.request = request

    def get_round(self, id):
        round = Round.objects.filter(id=id).first()
        if not round:
            raise ObjectNotFoundException("Round group not found")

        serializer = RoundDetailSerializer(round, context={"request": self.request})
        return serializer.data
