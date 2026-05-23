from apps.core.models import Management, Goal, Document
from rest_framework import serializers


class ManagementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Management
        fields = ["id", "name", "job_title", "image"]


class GoalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Goal
        fields = ["id", "name", "description"]


class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = ["id", "charter", "regulations", "minutes"]


class ManagementDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Management
        fields = ["id", "name", "job_title", "image", "phone_number", "email"]
