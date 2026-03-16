from rest_framework.views import APIView
from apps.core.swagger import auto_schema
from apps.tournament.api.v1.services.tournaments import (
    TournamentService,
    TournamentGroupService,
    RoundService,
    TournamentResultService,
)


class TournamentListAPIView(APIView):
    @auto_schema(
        services_map={200: TournamentService},
        tags=["Tournament"],
        operation_description="Tournament list",
    )
    def get(self, request, *args, **kwargs):
        service = TournamentService(request=request)
        response = service.get_tournaments()
        return response


class TournamentDetailAPIView(APIView):
    @auto_schema(
        services_map={200: TournamentService},
        tags=["Tournament"],
        operation_description="Tournament detail",
    )
    def get(self, request, *args, **kwargs):
        service = TournamentService(request=request)
        response = service.get_tournamnet(id=kwargs.get("id"))
        return response


class TournamentGroupDetailAPIView(APIView):
    @auto_schema(
        services_map={200: TournamentService},
        tags=["Tournament"],
        operation_description="Tournament group detail",
    )
    def get(self, request, *args, **kwargs):
        service = TournamentGroupService(request=request)
        response = service.get_tournamnet_group(id=kwargs.get("id"))
        return response


class RoundResultAPIView(APIView):
    @auto_schema(
        services_map={200: RoundService},
        tags=["Tournament"],
        operation_description="Round result detail",
    )
    def get(self, request, *args, **kwargs):
        service = RoundService(request=request)
        response = service.get_round(id=kwargs.get("id"))
        return response


class TournamentResultAPIView(APIView):
    @auto_schema(
        services_map={200: TournamentResultService},
        tags=["Tournament"],
        operation_description="Tournament result ",
    )
    def get(self, request, *args, **kwargs):
        service = TournamentResultService(request=request)
        response = service.get_tournaments_result(id=kwargs.get("id"))
        return response
