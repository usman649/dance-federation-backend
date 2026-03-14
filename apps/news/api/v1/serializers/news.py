from rest_framework import serializers
from apps.news.models import News, NewsGallery


class NewsCategorySerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()


class NewsGallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsGallery
        fields = ["id", "image", "news"]


class NewsSerializer(serializers.ModelSerializer):
    category = NewsCategorySerializer(read_only=True)

    class Meta:
        model = News
        fields = ["id", "name", "description", "category", "image", "created_at"]


class NewsDetailSerializer(serializers.ModelSerializer):
    category = NewsCategorySerializer(read_only=True)
    gallery = NewsGallerySerializer(read_only=True, many=True, source="images")
    recommendation = NewsSerializer(read_only=True, many=True)

    class Meta:
        model = News
        fields = [
            "id",
            "name",
            "description",
            "category",
            "image",
            "created_at",
            "gallery",
            "recommendation",
        ]
