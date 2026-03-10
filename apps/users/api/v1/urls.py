from django.urls import path
from apps.users.api.v1.views.users import (
    JudgeListAPIView,
    JudgeDetailAPIView,
    TeacherDetailAPIView,
    TeacherListAPIView,
    StudentListAPIView,
    StudentDetailAPIView,
    AnnouncementAPIView,
)

urlpatterns = [
    path("judges/", JudgeListAPIView.as_view(), name="judge_list"),
    path("judges/<int:pk>/", JudgeDetailAPIView.as_view(), name="judge_detail"),
    path("teachers/", TeacherListAPIView.as_view(), name="teacher_list"),
    path("teachers/<int:pk>/", TeacherDetailAPIView.as_view(), name="judge_detail"),
    path("students/", StudentListAPIView.as_view(), name="student_list"),
    path("students/<int:pk>/", StudentDetailAPIView.as_view(), name="student_detail"),
    path("announcements/", AnnouncementAPIView.as_view(), name="announcement"),
]
