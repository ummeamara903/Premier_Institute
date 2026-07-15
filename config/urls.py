from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),

    path("courses/", include("courses.urls")),
    path("admissions/", include("admissions.urls")),
    path("gallery/", include("gallery.urls")),
    path("notices/", include("notices.urls")),

    # Dashboard sub-sections (role-gated inside each view)
    path("dashboard/student/", include("students.urls")),
    path("dashboard/teacher/", include("teachers.urls")),
    path("dashboard/teacher/attendance/", include("attendance.urls")),

    # Public site (home/about/facilities/contact) - kept last, catches "/"
    path("", include("website.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
