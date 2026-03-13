from django.urls import path
from apps.core.api.v1 import views

from apps.core.api.v1.views.clubs import ClubListAPIView
from apps.core.api.v1.views.contact import ContactMessageAPIView
from apps.core.api.v1.views.announcements import AnnouncementAPIView

urlpatterns = [
    path("clubs/", ClubListAPIView.as_view(), name="clubs list"),
    path("contact/", ContactMessageAPIView.as_view(), name="contact_message"),
    path("announcements/", AnnouncementAPIView.as_view(), name="announcement"),
    path("about/", views.AboutUsAPIView.as_view(), name="about"),
    path("management/", views.ManagementAPIView.as_view(), name="management"),
    path("history/", views.HistoryAPIView.as_view(), name="history"),
    path("statistics/", views.StatisticsAPIView.as_view(), name="statistics"),
]
