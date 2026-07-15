from django.urls import path

from . import views

app_name = "teachers"

urlpatterns = [
    path("profile/", views.TeacherProfileView.as_view(), name="profile"),
    path("students/", views.TeacherStudentListView.as_view(), name="students"),
    path("notices/", views.TeacherNoticesView.as_view(), name="notices"),
]
