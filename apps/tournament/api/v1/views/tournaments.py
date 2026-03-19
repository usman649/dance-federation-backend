from rest_framework.views import APIView
from apps.core.swagger import auto_schema
from apps.tournament.api.v1.services.tournaments import (
    TournamentResultService,
)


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
