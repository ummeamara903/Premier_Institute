from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.views.generic import TemplateView

from .mixins import (
    AdminRequiredMixin, TeacherRequiredMixin, StudentRequiredMixin,
    DashboardContextMixin,
)
from .models import User


class RoleAwareLoginView(auth_views.LoginView):
    """Single login form for all roles; template shared across the site."""
    template_name = "registration/login.html"
    redirect_authenticated_user = True


class RoleAwareLogoutView(auth_views.LogoutView):
    pass


@login_required
def post_login_redirect(request):
    """
    Sends a freshly logged-in user to the correct dashboard based on role.
    Kept as a single small view instead of branching logic scattered
    across multiple apps.
    """
    role = request.user.role
    if role == User.Role.ADMIN:
        return redirect("accounts:admin_dashboard")
    if role == User.Role.TEACHER:
        return redirect("accounts:teacher_dashboard")
    return redirect("accounts:student_dashboard")


# ------------------------------------------------------------------
# Dashboard landing views (role-gated).
# These are minimal for now — full dashboard content/widgets are
# built out in the Views step. Kept here since they are simple
# entry points shared by no single domain app.
# ------------------------------------------------------------------
class AdminDashboardView(DashboardContextMixin, AdminRequiredMixin, TemplateView):
    template_name = "dashboards/admin/dashboard.html"

    def get_context_data(self, **kwargs):
        from admissions.models import Admission
        from courses.models import Course
        from students.models import StudentProfile
        from teachers.models import TeacherProfile

        ctx = super().get_context_data(**kwargs)
        ctx["total_students"] = StudentProfile.objects.count()
        ctx["total_teachers"] = TeacherProfile.objects.count()
        ctx["total_courses"] = Course.objects.filter(is_active=True).count()
        ctx["pending_admissions"] = Admission.objects.filter(status=Admission.Status.PENDING).count()
        return ctx


class TeacherDashboardView(DashboardContextMixin, TeacherRequiredMixin, TemplateView):
    template_name = "dashboards/teacher/dashboard.html"


class StudentDashboardView(DashboardContextMixin, StudentRequiredMixin, TemplateView):
    template_name = "dashboards/student/dashboard.html"
