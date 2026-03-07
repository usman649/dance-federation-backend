from django.urls import path

from apps.core.api.v1.views.clubs import ClubApiView

urlpatterns = [
    path("clubs/", ClubApiView.as_view(), name = "clubs list"),
]