from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from .models import User


class RoleRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """
    Base mixin for class-based views that must be restricted to a single role.
    Subclass and set `allowed_role` to one of User.Role values.
    Usage:
        class AdminDashboardView(RoleRequiredMixin, TemplateView):
            allowed_role = User.Role.ADMIN
            template_name = "dashboards/admin/dashboard.html"
    """
    allowed_role = None
    raise_exception = False  # redirects to login instead of a hard 403

    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.role == self.allowed_role


class AdminRequiredMixin(RoleRequiredMixin):
    allowed_role = User.Role.ADMIN


class TeacherRequiredMixin(RoleRequiredMixin):
    allowed_role = User.Role.TEACHER


class StudentRequiredMixin(RoleRequiredMixin):
    allowed_role = User.Role.STUDENT


# ------------------------------------------------------------------
# Sidebar links per role, shared by every dashboard template via
# templates/components/sidebar.html. Centralised here so the nav
# stays consistent no matter which app's view renders the page.
# ------------------------------------------------------------------
SIDEBAR_LINKS = {
    User.Role.ADMIN: [
        ("Overview", "accounts:admin_dashboard"),
        ("Courses", "admin:courses_course_changelist"),
        ("Admissions", "admin:admissions_admission_changelist"),
        ("Students", "admin:students_studentprofile_changelist"),
        ("Teachers", "admin:teachers_teacherprofile_changelist"),
        ("Gallery", "admin:gallery_gallery_changelist"),
        ("Notices", "admin:notices_notice_changelist"),
    ],
    User.Role.TEACHER: [
        ("Overview", "accounts:teacher_dashboard"),
        ("My Profile", "teachers:profile"),
        ("Students", "teachers:students"),
        ("Mark Attendance", "attendance:mark"),
        ("Notices", "teachers:notices"),
    ],
    User.Role.STUDENT: [
        ("Overview", "accounts:student_dashboard"),
        ("My Profile", "students:profile"),
        ("Attendance", "students:attendance"),
        ("Notices", "students:notices"),
    ],
}


class DashboardContextMixin:
    """Injects role-appropriate sidebar links into every dashboard view."""

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["sidebar_links"] = SIDEBAR_LINKS.get(self.request.user.role, [])
        return ctx
