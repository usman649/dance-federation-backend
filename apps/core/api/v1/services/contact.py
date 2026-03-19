from apps.core.api.v1.serializers.contact import (
    ContactSerializer,
    ContactMessageSerializer,
    OfficialSerializer,
)
from apps.core.models import Contact, Official
from apps.core.services import BaseResponse
from rest_framework import status
from apps.core.exceptions import ObjectNotFoundException


class ContactMessageService(BaseResponse):
    response_serializer_class = ContactMessageSerializer

    def __init__(self, request):
        self.request = request

    def create_message(self):
        serializer = ContactMessageSerializer(data=self.request.data)
        if serializer.is_valid():
            serializer.save()
            serializer = serializer.data
        return self.get_response(serializer, status=status.HTTP_200_OK)

    def get_contact(self):
        contact = Contact.objects.filter(main=True).first()
        serializer = ContactSerializer(contact, context={"request": self.request}).data
        return self.get_response(serializer, status=status.HTTP_200_OK)


class OfficialService(BaseResponse):
    response_serializer_class = OfficialSerializer

    def __init__(self, request):
        self.request = request

    def get_officials(self, *args, **kwargs):
        officials = Official.objects.all()
        serializer = OfficialSerializer(
            officials, many=True, context={"request": self.request}
        ).data
        return self.get_response(serializer, status=status.HTTP_200_OK)

    def get_official_detail(self, pk, *args, **kwargs):
        official = Official.objects.filter(id=pk).first()
        if not official:
            raise ObjectNotFoundException()
        serializer = OfficialSerializer(
            official, context={"request": self.request}
        ).data
        return self.get_response(serializer, status=status.HTTP_200_OK)
