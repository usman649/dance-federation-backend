from apps.core.models import AboutUs, Management, History, Goal
from rest_framework import serializers


class ManagementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Management
        fields = ["id", "name", "job_title", "image"]


class HistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = ["id", "name", "description", "image"]


class AboutUsSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutUs
        fields = ["id", "name", "description"]


class GoalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Goal
        fields = ["id", "name", "description"]
