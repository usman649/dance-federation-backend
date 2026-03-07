from rest_framework.views import APIView
from apps.news.api.v1.services.news import (
    NewsListService,
    NewsDetailService
)
from drf_yasg.utils import swagger_auto_schema
from rest_framework.response import Response
from drf_yasg import openapi
from rest_framework import status

class NewsListAPIView(APIView):
    @swagger_auto_schema(
        tags=["News"],
        operation_description="News list",
        manual_parameters=[
            openapi.Parameter(
                name='category_id',
                in_=openapi.IN_QUERY,
                description='Category id',
                type=openapi.TYPE_INTEGER,
            )
        ],

    )
    def get(self,request, *args, **kwargs):
        category_id = request.query_params.get('category_id')
        service = NewsListService(request=request)
        news = service.get_news(category_id=category_id)
        return Response(news, status=status.HTTP_200_OK)

class NewsDetailAPIView(APIView):
    @swagger_auto_schema(
        tags=["News"],
        operation_description="News detail",
    )
    def get(self, request, *args, **kwargs):
        pk = kwargs.get('pk')
        service = NewsDetailService(request=request)
        news_detail = service.get_news_detail(pk=pk)
        return Response(news_detail, status=status.HTTP_200_OK)












