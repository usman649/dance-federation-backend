from rest_framework import serializers
from apps.core.models import Club
from apps.core.api.v1.serializers.about_us import ManagementSerializer


class ClubListSerializer(serializers.ModelSerializer):
    management = ManagementSerializer(read_only=True)

class ClubSerializer(serializers.ModelSerializer):
    management = ManagementSerializer(read_only=True)

    class Meta:
        model = Club
        fields = (
            "id",
            "name",
            "address",
            "image",
            "phone_number",
            "instagram",
            "management",
        )
