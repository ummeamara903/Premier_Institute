from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.generic import TemplateView

from courses.models import Course
from gallery.models import Gallery
from notices.models import Notice

from .forms import ContactMessageForm


class HomeView(TemplateView):
    template_name = "website/home.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["featured_courses"] = Course.objects.filter(is_active=True)[:3]
        ctx["latest_notices"] = Notice.objects.filter(is_active=True, audience=Notice.Audience.ALL)[:3]
        ctx["gallery_preview"] = Gallery.objects.all()[:6]
        return ctx


class AboutView(TemplateView):
    template_name = "website/about.html"


class FacilitiesView(TemplateView):
    template_name = "website/facilities.html"


def contact_view(request):
    if request.method == "POST":
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! Your message has been sent. We'll get back to you soon.")
            return redirect("website:contact")
    else:
        form = ContactMessageForm()
    return render(request, "website/contact.html", {"form": form})
