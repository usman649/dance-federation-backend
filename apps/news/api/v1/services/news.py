from django.utils import timezone
from rest_framework import status
from rest_framework.response import Response

from apps.core.services import BaseResponse
from apps.news.models import (
    News,
    NewsGallery,
)
from apps.news.api.v1.serializers.news import (
    NewsSerializer,
    NewsDetailSerializer,
    NewsGallerySerializer,
)
from apps.core.exceptions import ObjectNotFoundException


class NewsService(BaseResponse):
    response_serializer_class = NewsSerializer

    def __init__(self, request):
        self.request = request

    def get_news_list(self, *args, **kwargs):
        request = self.request
        category = self.request.query_params.get("category")
        news_queryset = News.objects.all()

        if category in [News.Category.NEWS, News.Category.ANNOUNCEMENTS]:
            news_queryset = news_queryset.filter(category=category)
        today = timezone.now().date()
        new_queryset = news_queryset.filter(created_at__date=today).order_by(
            "-created_at"
        )
        old_queryset = news_queryset.filter(created_at__date__lt=today).order_by(
            "-created_at"
        )
        new_data = NewsSerializer(
            new_queryset, many=True, context={"request": self.request}
        ).data
        old_data = NewsSerializer(
            old_queryset, many=True, context={"request": self.request}
        ).data
        paginated_response = self.get_paginated_response(old_data, request)
        paginated_data = paginated_response.data

        result = {"new_objects": new_data, "old_objects": paginated_data}

        return Response(result, status=status.HTTP_200_OK)


class NewsDetailService(BaseResponse):
    response_serializer_class = NewsDetailSerializer

    def __init__(self, request):
        self.request = request

    def get_news_detail(self, pk, *args, **kwargs):
        main_news = News.objects.filter(id=pk).first()
        if not main_news:
            raise ObjectNotFoundException()

        recommendation = News.objects.filter(category=main_news.category).exclude(
            id=pk
        )[:5]

        main_serializer = NewsDetailSerializer(
            main_news, context={"request": self.request}
        )
        rec_serializer = NewsDetailSerializer(
            recommendation, many=True, context={"request": self.request}
        )

        result = main_serializer.data
        result["recommendation"] = rec_serializer.data
        return self.get_response(result, status=status.HTTP_200_OK)


class GalleryService(BaseResponse):
    response_serializer_class = NewsGallerySerializer

    def __init__(self, request):
        self.request = request

    def get_gallery(self, *args, **kwargs):
        request = self.request
        gallery = NewsGallery.objects.all()
        serializer = NewsGallerySerializer(
            gallery, many=True, context={"request": self.request}
        ).data
        return self.get_paginated_response(
            serializer, request, status=status.HTTP_200_OK
        )
