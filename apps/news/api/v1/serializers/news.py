from rest_framework import serializers
from apps.news.models import News, NewsGallery, Gallery


class NewsGallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsGallery
        fields = ["id", "image", "news"]


class NewsSerializer(serializers.ModelSerializer):
    class Meta:
        model = News
        fields = ["id", "name", "description", "category", "image", "created_at"]


class NewsDetailSerializer(serializers.ModelSerializer):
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
            "link",
            "gallery",
            "recommendation",
        ]


class GallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = Gallery
        fields = ["id", "image"]
