from rest_framework import serializers
from apps.tournament.models import FinalResult, JudgePanel, RoundResult, File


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


class TournamentGroupSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()
    category = CategorySerializer()
    programm = ProgrammSerializer()

    dancers_count = serializers.SerializerMethodField()
    judges_count = serializers.SerializerMethodField()

    def get_dancers_count(self, obj):
        return (
            RoundResult.objects.filter(round__group=obj)
            .values("dancer")
            .distinct()
            .count()
        )

    def get_judges_count(self, obj):
        return (
            JudgePanel.objects.filter(tournament_group__group=obj)
            .values("judge")
            .distinct()
            .count()
        )


class TournamentListSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()
    date = serializers.DateField()
    city = CitySerializer()
    groups_count = serializers.SerializerMethodField()

    def get_groups_count(self, obj):
        return obj.groups.count()


class TournamentDetailSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()
    date = serializers.DateField()
    city = CitySerializer()
    rank = serializers.CharField()
    organizer = serializers.CharField()
    сounting_commission = serializers.CharField()
    groups = TournamentGroupSerializer(many=True)


class RoundSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    number = serializers.IntegerField()
    round_name = serializers.CharField()
    dance = serializers.CharField()
    dancers_count = serializers.SerializerMethodField()

    def get_dancers_count(self, obj):
        return RoundResult.objects.filter(round=obj).values("dancer").distinct().count()


class FinalResultSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField()
    dancer_name = serializers.CharField(source="dancer.full_name")
    dancer_city = serializers.CharField(source="dancer.city.name")
    dancer_teacher = serializers.CharField(source="dancer.teacher.full_name")
    dancer_class = serializers.CharField(source="dancer.classes.name")

    class Meta:
        model = FinalResult
        fields = [
            "id",
            "place",
            "number",
            "dancer_name",
            "dancer_city",
            "dancer_teacher",
            "dancer_class",
            "points",
        ]


class TournamentGroupDetailSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()
    date = serializers.DateField()
    tournament_name = serializers.CharField(source="tournament.name")
    city = CitySerializer(source="tournament.city")
    dancers_count = serializers.SerializerMethodField()
    judges = serializers.SerializerMethodField()
    final_results = serializers.SerializerMethodField()

    def get_dancers_count(self, obj):
        return RoundResult.objects.filter(round=obj).values("dancer").distinct().count()

    def get_judges(self, obj):
        judge_panels = (
            JudgePanel.objects.filter(tournament_group=obj)
            .select_related("judge", "judge__city")
            .distinct()
        )
        return JudgePanelSerializer(judge_panels, many=True).data

    def get_final_results(self, obj):
        final_results = FinalResult.objects.filter(group=obj).select_related(
            "dancer",
            "dancer__city",
            "dancer__teacher",
            "dancer__classes",
        )
        return FinalResultSerializer(final_results, many=True).data


class RoundResultSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    number = serializers.IntegerField()
    dancer_name = serializers.CharField(source="dancer.full_name")
    ratings = serializers.IntegerField()
    place = serializers.IntegerField()
    sum = serializers.FloatField()


class RoundDetailSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    number = serializers.CharField()
    round_name = serializers.CharField()
    group_name = serializers.CharField(source="group.name")
    dancers_count = serializers.SerializerMethodField()
    judges = serializers.SerializerMethodField()
    dancers = serializers.SerializerMethodField()

    def get_dancers_count(self, obj):
        return RoundResult.objects.filter(round=obj).values("dancer").distinct().count()

    def get_judges(self, obj):
        judge_panels = (
            JudgePanel.objects.filter(tournament_group=obj)
            .select_related("judge", "judge__city")
            .distinct()
        )
        return JudgePanelSerializer(judge_panels, many=True).data

    def get_dancers(self, obj):
        results = RoundResult.objects.filter(round=obj).select_related("dancer")
        return RoundResultSerializer(results, many=True).data


class FileSerializer(serializers.ModelSerializer):
    class Meta:
        model = File
        fields = [
            "id",
            "name",
            "tournament",
            "file",
        ]
