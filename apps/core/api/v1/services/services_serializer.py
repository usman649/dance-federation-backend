from rest_framework import serializers


class ServicesDefaultResponseSerializer(serializers.Serializer):
    message = serializers.CharField(default="Ok")
    result = serializers.JSONField(default={})
