from django.urls import path

from . import views

app_name = "website"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("about/", views.AboutView.as_view(), name="about"),
    path("facilities/", views.FacilitiesView.as_view(), name="facilities"),
    path("contact/", views.contact_view, name="contact"),
    path("faqs/", views.TemplateView.as_view(
        template_name="website/faqs.html"
    ), name="faqs"),
]
