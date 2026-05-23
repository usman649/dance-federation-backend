from django.urls import path
from apps.tournament.api.v1 import views

urlpatterns = [
    path(
        "",
        views.TournamentListAPIView.as_view(),
        name="tournament-list",
    ),
    path(
        "<int:id>/",
        views.TournamentDetailAPIView.as_view(),
        name="tournament-detail",
    ),
    path(
        "<int:id>/result/",
        views.TournamentResultAPIView.as_view(),
    ),
]
