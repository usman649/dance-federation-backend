from rest_framework.views import APIView
from drf_yasg.utils import swagger_auto_schema
from rest_framework.response import Response
from apps.tournament.api.v1.services.tournaments import (
    TournamentService,
    TournamentGroupService,
    RoundService,
)


class TournamentListAPIView(APIView):
    @swagger_auto_schema(
        tags=["Tournament"],
        operation_description="Tournament list",
    )
    def get(self, request, *args, **kwargs):
        service = TournamentService(request=request)
        response = service.get_tournaments()
        return Response(response)


class TournamentDetailAPIView(APIView):
    @swagger_auto_schema(
        tags=["Tournament"],
        operation_description="Tournament detail",
    )
    def get(self, request, *args, **kwargs):
        service = TournamentService(request=request)
        response = service.get_tournamnet(id=kwargs.get("id"))
        return Response(response)


class TournamentGroupDetailAPIView(APIView):
    @swagger_auto_schema(
        tags=["Tournament"], operation_description="Tournament group detail"
    )
    def get(self, request, *args, **kwargs):
        service = TournamentGroupService(request=request)
        response = service.get_tournamnet_group(id=kwargs.get("id"))
        return Response(response)


class RoundResultAPIView(APIView):
    @swagger_auto_schema(
        tags=["Tournament"],
        operation_description="Round result detail",
    )
    def get(self, request, *args, **kwargs):
        service = RoundService(request=request)
        response = service.get_round(id=kwargs.get("id"))
        return Response(response)
