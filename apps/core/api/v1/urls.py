from django.urls import path
from apps.core.api.v1 import views
from apps.core.api.v1.views import DocumentAPIView

from apps.core.api.v1.views.clubs import ClubAPIView
from apps.core.api.v1.views.contact import (
    ContactMessageAPIView,
    OfficialAPIView,
    OfficialDetailAPIView,
)
from apps.core.api.v1.views.announcements import AnnouncementAPIView

urlpatterns = [
    path("clubs/", ClubAPIView.as_view(), name="clubs list"),
    path("contact/", ContactMessageAPIView.as_view(), name="contact_message"),
    path("announcements/", AnnouncementAPIView.as_view(), name="announcement"),
    path("management/", views.ManagementAPIView.as_view(), name="management"),
    path(
        "management/<int:pk>/",
        views.ManagementDetailAPIView.as_view(),
        name="management_detail",
    ),
    path("statistics/", views.StatisticsAPIView.as_view(), name="statistics"),
    path("goals/", views.GoalAPIView.as_view(), name="goals"),
    path("officials/", OfficialAPIView.as_view(), name="officials"),
    path("official/<int:pk>/", OfficialDetailAPIView.as_view(), name="official_detail"),
    path("documents/", DocumentAPIView.as_view(), name="documents"),
]
