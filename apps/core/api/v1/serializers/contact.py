from rest_framework import serializers

from apps.core.models import ContactMessage, Contact, Official


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ("id", "full_name", "email", "topic", "message")


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ("id", "phone_number", "email", "address", "instagram", "youtube")


class OfficialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Official
        fields = ("id", "full_name", "image", "phone_number", "email", "job_title")
