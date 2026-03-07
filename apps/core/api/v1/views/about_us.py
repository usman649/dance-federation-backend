from rest_framework.views import APIView
from rest_framework.response import Response
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from apps.core.api.v1.services.about_us import AboutUsService
from rest_framework import status

class AboutUsAPIView(APIView):
    @swagger_auto_schema(
        tags=['About Us'],
        operation_summary='About Us',
    )
    def get(self, request, *args, **kwargs):
        service = AboutUsService(request=request)
        about_us = service.get_about_us()
        return Response(about_us, status=status.HTTP_200_OK)
