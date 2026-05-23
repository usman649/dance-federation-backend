from apps.core.models import Club
from apps.core.api.v1.serializers.clubs import ClubListSerializer


class ClubListService:
from apps.core.api.v1.serializers.clubs import ClubSerializer
from apps.core.services import BaseResponse
from rest_framework import status


class ClubService(BaseResponse):
    response_serializer_class = ClubSerializer

    def __init__(self, request):
        self.request = request

    def get_clubs(self, *args, **kwargs):
        request = self.request
        clubs = Club.objects.all()
        serializer = ClubListSerializer(
            clubs, many=True, context={"request": self.request}
        )
        return serializer.data
        serializer = ClubSerializer(
            clubs, many=True, context={"request": self.request}
        ).data
        return self.get_paginated_response(
            serializer, request, status=status.HTTP_200_OK
        )
