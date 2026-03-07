from django.urls import include, path

urlpatterns = [
    path(
        "v1/news/",
        include(
            ("apps.news.api.v1.urls", "news"),
            namespace="news",
        ),
    ),
]

