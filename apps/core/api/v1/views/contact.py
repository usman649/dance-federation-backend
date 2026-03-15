from rest_framework.views import APIView
from apps.core.api.v1.serializers.contact import ContactMessageSerializer
from apps.core.api.v1.services.contact import ContactMessageService
from apps.core.swagger import auto_schema


class ContactMessageAPIView(APIView):
    @auto_schema(
        services_map={200: ContactMessageService},
        tags=["Contact"],
        operation_description="Contact message",
        request_body=ContactMessageSerializer,
    )
    def post(self, request, *args, **kwargs):
        service = ContactMessageService(request=request)
        message = service.create_message()
        return message

    @auto_schema(
        services_map={200: ContactMessageService},
        tags=["Contact"],
        operation_description="Contact",
    )
    def get(self, request, *args, **kwargs):
        service = ContactMessageService(request=request)
        message = service.get_contact()
        return message
