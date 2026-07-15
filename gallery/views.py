from django.shortcuts import render
from .models import Gallery


def gallery_list(request):
    images = Gallery.objects.all()

    return render(request, "gallery/list.html", {
        "images": images,
    })