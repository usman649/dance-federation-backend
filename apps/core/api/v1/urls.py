from django.urls import path
from apps.core.api.v1 import views

from apps.core.api.v1.views.contact import ContactMessageAPIView
from apps.core.api.v1.views.clubs import ClubAPIView
from apps.core.api.v1.views.contact import ContactMessageAPIView, OfficialAPIView
from apps.core.api.v1.views.announcements import AnnouncementAPIView
from apps.core.api.v1.views.clubs import ClubListAPIView

urlpatterns = [
    path("clubs/", ClubListAPIView.as_view(), name="clubs"),
    path("clubs/", ClubAPIView.as_view(), name="clubs list"),
    path("contact/", ContactMessageAPIView.as_view(), name="contact_message"),
    path("announcements/", AnnouncementAPIView.as_view(), name="announcement"),
    path("about/", views.AboutUsAPIView.as_view(), name="about"),
    path("management/", views.ManagementAPIView.as_view(), name="management"),
    path("statistics/", views.StatisticsAPIView.as_view(), name="statistics"),
    path("goals/", views.GoalAPIView.as_view(), name="goals"),
    path("officials/", OfficialAPIView.as_view(), name="officials"),
]
