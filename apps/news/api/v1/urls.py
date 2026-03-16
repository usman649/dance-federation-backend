from django.urls import path
from apps.news.api.v1 import views

urlpatterns = [
    path("", views.NewsListAPIView.as_view(), name="news_list"),
    path("news/<int:pk>/", views.NewsDetailAPIView.as_view(), name="news_detail"),
    path("gallery/", views.GalleryListAPIView.as_view(), name="gallery_list"),
]
