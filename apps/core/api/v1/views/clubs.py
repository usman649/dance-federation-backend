from rest_framework.views import APIView
from apps.core.swagger import auto_schema
from apps.core.api.v1.services.clubs import ClubService


class ClubAPIView(APIView):
    @auto_schema(
        services_map={200: ClubService},
        tags=["Clubs"],
        operation_description="Club List",
    )
    def get(self, request, *args, **kwargs):
        service = ClubService(request=request)
        data = service.get_clubs()
        return data
