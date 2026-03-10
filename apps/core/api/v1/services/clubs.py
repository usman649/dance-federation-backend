from apps.core.api.v1.serializers.clubs import ClubSerializer, ContactSerializer, ContactMessageSerializer
from apps.core.models import Contact
from apps.users.models import Club


class ClubService:
    def __init__(self, request):
        self.request = request

    def get_club_list(self):
        clubs = Club.objects.all()
        serializer = ClubSerializer(clubs, many=True, context={"request": self.request})
        return serializer.data


class ContactMessageService:
    def __init__(self, request):
        self.request = request

    def create_message(self):
        serializer = ContactMessageSerializer(data=self.request.data)
        if serializer.is_valid():
            serializer.save()
        return serializer.data

    def get_contact(self):
        contact = Contact.objects.filter(main=True).first()
        serializer = ContactSerializer(contact, context={'request': self.request})
        return serializer.data