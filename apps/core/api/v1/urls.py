from django.urls import path

from apps.core.api.v1.views.clubs import ClubApiView
from apps.core.api.v1.views.contact import ContactMessageAPIView
from apps.core.api.v1.views.announcements import AnnouncementAPIView

urlpatterns = [
    path("clubs/", ClubApiView.as_view(), name="clubs list"),
    path("contact/", ContactMessageAPIView.as_view(), name="contact_message"),
    path("announcements/", AnnouncementAPIView.as_view(), name="announcement"),
]
