from rest_framework import status

from apps.core.api.v1.serializers.contact import (
    ContactSerializer,
    ContactMessageSerializer,
)
from apps.core.models import Contact
from apps.core.services import BaseResponse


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
