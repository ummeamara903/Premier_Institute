from django.views.generic import TemplateView

from accounts.mixins import TeacherRequiredMixin, DashboardContextMixin
from notices.models import Notice
from students.models import StudentProfile


class TeacherProfileView(DashboardContextMixin, TeacherRequiredMixin, TemplateView):
    template_name = "dashboards/teacher/profile.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["profile"] = self.request.user.teacher_profile
        return ctx


class TeacherStudentListView(DashboardContextMixin, TeacherRequiredMixin, TemplateView):
    template_name = "dashboards/teacher/students.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        course_id = self.request.GET.get("course")
        students = StudentProfile.objects.select_related("user", "course")
        if course_id:
            students = students.filter(course_id=course_id)
        ctx["students"] = students
        return ctx


class TeacherNoticesView(DashboardContextMixin, TeacherRequiredMixin, TemplateView):
    template_name = "dashboards/teacher/notices.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["notices"] = Notice.objects.filter(
            is_active=True
        ).filter(
            audience__in=[Notice.Audience.ALL, Notice.Audience.TEACHER]
        )
        return ctx
