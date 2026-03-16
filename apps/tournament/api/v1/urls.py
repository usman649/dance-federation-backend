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
        "group/<int:id>/",
        views.TournamentGroupDetailAPIView.as_view(),
        name="tournament-group-detail",
    ),
    path("round/<int:id>/", views.RoundResultAPIView.as_view(), name="round-result"),
    path(
        "<int:id>/result/",
        views.TournamentResultAPIView.as_view(),
    ),
]
