from django.shortcuts import render

from .models import Notice


def notice_list(request):
    notices = Notice.objects.filter(is_active=True, audience=Notice.Audience.ALL)
    return render(request, "notices/list.html", {"notices": notices})
