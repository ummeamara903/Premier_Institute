from django.shortcuts import render
from django.views.generic import TemplateView

from accounts.mixins import StudentRequiredMixin, DashboardContextMixin
from attendance.models import Attendance
from notices.models import Notice


class StudentProfileView(DashboardContextMixin, StudentRequiredMixin, TemplateView):
    template_name = "dashboards/student/profile.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["profile"] = self.request.user.student_profile
        return ctx


class StudentAttendanceView(DashboardContextMixin, StudentRequiredMixin, TemplateView):
    template_name = "dashboards/student/attendance.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        profile = self.request.user.student_profile
        records = Attendance.objects.filter(student=profile)
        total = records.count()
        present = records.filter(status=Attendance.Status.PRESENT).count()
        ctx["records"] = records
        ctx["total"] = total
        ctx["present"] = present
        ctx["percentage"] = round((present / total) * 100, 1) if total else 0
        return ctx


class StudentNoticesView(DashboardContextMixin, StudentRequiredMixin, TemplateView):
    template_name = "dashboards/student/notices.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["notices"] = Notice.objects.filter(
            is_active=True
        ).filter(
            audience__in=[Notice.Audience.ALL, Notice.Audience.STUDENT]
        )
        return ctx
