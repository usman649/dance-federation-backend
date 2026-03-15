from rest_framework.views import APIView
from apps.news.api.v1.services.news import (
    NewsService,
    NewsDetailService,
    GalleryService,
)
from drf_yasg import openapi
from apps.core.swagger import auto_schema


class NewsListAPIView(APIView):
    @auto_schema(
        services_map={200: NewsService},
        tags=["News"],
        operation_description="News list",
        manual_parameters=[
            openapi.Parameter(
                name="category",
                in_=openapi.IN_QUERY,
                description="Category",
                type=openapi.TYPE_STRING,
            )
        ],
    )
    def get(self, request, *args, **kwargs):
        service = NewsService(request=request)
        news = service.get_news_list()
        return news


class NewsDetailAPIView(APIView):
    @auto_schema(
        services_map={200: NewsDetailService},
        tags=["News"],
        operation_description="News detail",
    )
    def get(self, request, *args, **kwargs):
        pk = kwargs.get("pk")
        service = NewsDetailService(request=request)
        news_detail = service.get_news_detail(pk=pk)
        return news_detail


class GalleryListAPIView(APIView):
    @auto_schema(
        services_map={200: GalleryService},
        tags=["Gallery"],
        operation_description="Gallery list",
    )
    def get(self, request, *args, **kwargs):
        service = GalleryService(request=request)
        gallery = service.get_gallery()
        return gallery
