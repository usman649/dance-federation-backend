from rest_framework import serializers

from apps.core.models import ContactMessage, Contact
from apps.users.models import Club


class ClubSerializer(serializers.ModelSerializer):
    class Meta:
        model = Club
        fields = ("id", "name")

