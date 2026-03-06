from django.urls import path

from apps.content.api.v1.views.views import GalleryApiView

urlpatterns = [
    path('gallery/', GalleryApiView.as_view(), name='gallery_list'),
]