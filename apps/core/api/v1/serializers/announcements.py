from rest_framework import serializers


class AnnouncementSerializer(serializers.Serializer):
    image = serializers.ImageField(read_only=True)
    link = serializers.CharField(read_only=True)
    is_active = serializers.BooleanField(read_only=True)
