from django.urls import path

from apps.users.api.v1.views.users import (
    JudgeAgeListAPIView,
    JudgeListAPIView,
    JudgeDetailAPIView,
    TeacherDetailAPIView,
    TeacherListAPIView,
    StudentListAPIView,
    StudentDetailAPIView,
    TeacherAgeListAPIView,
    StudentAgeListAPIView,
)

urlpatterns = [
    path("judges/age/", JudgeAgeListAPIView.as_view(), name="judge_age"),
    path("judges/", JudgeListAPIView.as_view(), name="judge_list"),
    path("judges/<int:pk>/", JudgeDetailAPIView.as_view(), name="judge_detail"),
    path("teachers/age/", TeacherAgeListAPIView.as_view(), name="teacher_age"),
    path("teachers/", TeacherListAPIView.as_view(), name="teacher_list"),
    path("teachers/<int:pk>/", TeacherDetailAPIView.as_view(), name="judge_detail"),
    path("students/age/", StudentAgeListAPIView.as_view(), name="student_age"),
    path("students/", StudentListAPIView.as_view(), name="student_list"),
    path("students/<int:pk>/", StudentDetailAPIView.as_view(), name="student_detail"),
]
