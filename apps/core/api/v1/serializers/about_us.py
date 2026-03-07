from apps.core.models import (
    AboutUs,
    Management,
    History
)
from rest_framework import serializers

class ManagementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Management
        fields = ['id','name','job_title','image']

class HistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = ['id','name','description','image']

class AboutUsSerializer(serializers.ModelSerializer):
    management = ManagementSerializer(read_only=True,many = True)
    history = HistorySerializer(read_only=True,many = True)
    statistic = serializers.SerializerMethodField()

    class Meta:
        model = AboutUs
        fields = ['id','name','description','management','history','statistic']

    def get_statistic(self,obj):
        return {
            'clubs':self.context.get('clubs',0),
            'students':self.context.get('students',0),
        }

