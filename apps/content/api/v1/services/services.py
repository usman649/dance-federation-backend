from typing import Any

from rest_framework import status
from rest_framework.response import Response

from apps.content.api.v1.serializers.serializer import GallerySerializer
from apps.content.models import Gallery
from apps.core.api.v1.services.services import BaseService


class GalleryService(BaseService):
    response_serializer_class = GallerySerializer

    def _execute(self, *args, **kwargs):
        gallery = Gallery.objects.filter(is_active=True).order_by("-created_at")
        serializer = GallerySerializer(gallery, many=True).data
        return Response(serializer, status=status.HTTP_200_OK)