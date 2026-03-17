from apps.core.models import AboutUs, Management, Goal, Document
from rest_framework import serializers


class ManagementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Management
        fields = ["id", "name", "job_title", "image"]


class AboutUsSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutUs
        fields = ["id", "name", "description"]


class GoalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Goal
        fields = ["id", "name", "description"]


class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = ["id", "charter", "regulations", "minutes"]
