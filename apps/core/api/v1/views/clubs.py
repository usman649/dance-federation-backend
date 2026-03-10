from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_yasg.utils import swagger_auto_schema

from apps.core.api.v1.serializers.clubs import ContactMessageSerializer
from apps.core.api.v1.services.clubs import ClubService, ContactMessageService


class ClubApiView(APIView):
    @swagger_auto_schema(
        tags=["Clubs"],
        operation_description="Club list",
    )
    def get(self, request):
        service = ClubService(request=request)
        clubs = service.get_club_list()
        return Response(clubs, status=status.HTTP_200_OK)


class ContactMessageAPIView(APIView):
    @swagger_auto_schema(
        tags=["Contact"],
        operation_description="Contact message",
        request_body=ContactMessageSerializer,
    )
    def post(self,request, *args, **kwargs):
        service = ContactMessageService(request=request)
        message = service.create_message()
        return Response(message, status=status.HTTP_201_CREATED)

    @swagger_auto_schema(
        tags=["Contact"],
        operation_description="Contact",
    )
    def get(self,request, *args, **kwargs):
        service = ContactMessageService(request=request)
        message = service.get_contact()
        return Response(message, status=status.HTTP_201_CREATED)