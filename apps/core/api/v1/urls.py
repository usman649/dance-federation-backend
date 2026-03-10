from django.urls import path

from apps.core.api.v1.views.clubs import ClubApiView
from apps.core.api.v1.views.contact import ContactMessageAPIView

urlpatterns = [
    path("clubs/", ClubApiView.as_view(), name = "clubs list"),
    path("contact/", ContactMessageAPIView.as_view(), name="contact_message"),

]