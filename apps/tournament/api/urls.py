from django.urls import include, path

urlpatterns = [
    path(
        "v1/tournament/",
        include(
            ("apps.tournament.api.v1.urls", "tournament"),
            namespace="tournament",
        ),
    ),
]
