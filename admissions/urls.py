from django.urls import path

from . import views

app_name = "admissions"

urlpatterns = [
    path("apply/", views.apply_view, name="apply"),
    path("success/", views.success_view, name="success"),
]
