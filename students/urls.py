from django.urls import path

from . import views

app_name = "students"

urlpatterns = [
    path("profile/", views.StudentProfileView.as_view(), name="profile"),
    path("attendance/", views.StudentAttendanceView.as_view(), name="attendance"),
    path("notices/", views.StudentNoticesView.as_view(), name="notices"),
]
