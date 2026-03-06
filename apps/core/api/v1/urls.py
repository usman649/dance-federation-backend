from django.urls import path
from apps.core.api.v1.views.view import Apiviews

urlpatterns = [
    path("pass/", Apiviews.as_view()),
]