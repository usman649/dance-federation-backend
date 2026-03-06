from rest_framework import viewsets
from rest_framework.views import APIView

from apps.content.api.v1.services.services import GalleryService
from apps.core.swagger import auto_schema


class GalleryApiView(APIView):
    @auto_schema(
        controller_map ={201: GalleryService},
        tags = ["Gallery"],
        operation_description = "gallery"
    )
    def get(self, request):
        return GalleryService(request=self.request).execute()