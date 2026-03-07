from apps.news.models import (
    News,
    NewsCategory,
    NewsGallery,
)
from apps.news.api.v1.serializers.news import (
    NewsSerializer,
    NewsCategorySerializer,
    NewsGallerySerializer,
    NewsDetailSerializer
)
from rest_framework.response import Response
from rest_framework import status

class NewsListService:
    def __init__(self,request):
        self.request = request

    def get_news(self,category_id=None,*args,**kwargs,):
        news = News.objects.all()
        if category_id:
            news = news.filter(category_id=category_id)

        serializer = NewsSerializer(
            news,
            many=True,
            context={'request':self.request}
        )
        return serializer.data

class NewsDetailService:
    def __init__(self,request):
        self.request = request

    def get_news_detail(self,pk,*args,**kwargs):
        main_news = News.objects.filter(id=pk).first()
        if not main_news:
            return Response({'error':'News not found'}, status=status.HTTP_404_NOT_FOUND)

        recommendation = News.objects.filter(category=main_news.category_id).exclude(id=pk)[:5]

        main_serializer = NewsDetailSerializer(main_news,context={'request':self.request})
        rec_serializer = NewsDetailSerializer(recommendation,many=True,context={'request':self.request})

        response = main_serializer.data
        response['recommendation'] = rec_serializer.data
        return response