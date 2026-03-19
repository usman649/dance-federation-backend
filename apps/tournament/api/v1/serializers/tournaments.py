from rest_framework import serializers
from apps.tournament.models import File


class CitySerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()


class CategorySerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()


class ProgrammSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()


class JudgePanelSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    full_name = serializers.CharField(source="judge.full_name")
    city = CitySerializer(source="judge.city")
    referee_category = serializers.CharField(source="judge.referee_category")


class TournamentListSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()
    date = serializers.DateField()
    city = CitySerializer()
    groups_count = serializers.SerializerMethodField()

    def get_groups_count(self, obj):
        return obj.groups.count()


class FileSerializer(serializers.ModelSerializer):
    class Meta:
        model = File
        fields = [
            "id",
            "name",
            "tournament",
            "file",
        ]
