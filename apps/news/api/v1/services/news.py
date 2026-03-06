from apps.news.models import (
    News,
    NewsCategory,
    NewsGallery,
)
from apps.news.api.v1.serializers.news import (
    NewsSerializer,
    NewsCategorySerializer,
    NewsGallerySerializer,
)
from rest_framework import status
from rest_framework.response import Response

class NewsListService:
    def __init__(self,request):
        self.request = request

    def execute(self,*args,**kwargs):
        return self.get()

    def get(self,*args,**kwargs):
        news = News.objects.all()
        serializer = NewsSerializer(
            news,
            many=True,
            context={'request':self.request}
        )
        return Response(serializer.data)


