from rest_framework.views import APIView
from apps.news.api.v1.services.news import NewsListService
from drf_yasg.utils import swagger_auto_schema

class NewsListAPIView(APIView):
    @swagger_auto_schema(
        tags=["News"],
        operation_description="News list",

    )
    def get(self,request, *args, **kwargs):
        return NewsListService(request=request)












