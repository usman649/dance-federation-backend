from rest_framework import serializers
from apps.news.models import (
    News,
    NewsCategory,
    NewsGallery
)

class NewsCategorySerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()

class NewsSerializer(serializers.ModelSerializer):
    category = NewsCategorySerializer(read_only=True)
    class Meta:
        model = News
        fields = ['id','name','description','image','category']

class NewsGallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsGallery
        fields = ['id','news','image']