from rest_framework.views import APIView
from apps.news.api.v1.services.news import NewsListService
from apps.core.swagger import auto_schema

class NewsListAPIView(APIView):
    @auto_schema(
        controller_map={200 : NewsListService},
        tags=["News"],
        operation_description="News list",

    )
    def get(self,request, *args, **kwargs):
        return NewsListService(request=request).execute()












