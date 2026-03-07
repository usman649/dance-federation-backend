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
from apps.core.exceptions import ObjectNotFoundException

class NewsListService:
    def __init__(self,request):
        self.request = request

    def get_news(self,category_id,*args,**kwargs):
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
            raise ObjectNotFoundException()

        recommendation = News.objects.filter(category=main_news.category_id).exclude(id=pk)[:5]

        main_serializer = NewsDetailSerializer(main_news,context={'request':self.request})
        rec_serializer = NewsDetailSerializer(recommendation,many=True,context={'request':self.request})

        result = main_serializer.data
        result['recommendation'] = rec_serializer.data
        return result