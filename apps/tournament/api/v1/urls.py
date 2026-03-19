from django.urls import path
from apps.tournament.api.v1 import views

urlpatterns = [
    path(
        "<int:id>/result/",
        views.TournamentResultAPIView.as_view(),
    ),
]
