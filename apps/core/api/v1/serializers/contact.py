from rest_framework import serializers

from apps.core.models import ContactMessage, Contact


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ("id", "full_name", "email", "topic", "message")


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ("id", "phone_number", "email", "address", "instagram", "youtube")
