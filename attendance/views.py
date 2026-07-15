from datetime import date

from django.contrib import messages
from django.shortcuts import redirect, render

from accounts.mixins import TeacherRequiredMixin, DashboardContextMixin
from django.views.generic import TemplateView
from students.models import StudentProfile

from .models import Attendance


class MarkAttendanceView(DashboardContextMixin, TeacherRequiredMixin, TemplateView):
    """
    Simple bulk attendance marking: teacher picks a course + date,
    then submits Present/Absent for each listed student in one form.
    """
    template_name = "dashboards/teacher/mark_attendance.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        course_id = self.request.GET.get("course")
        selected_date = self.request.GET.get("date") or date.today().isoformat()

        students = StudentProfile.objects.select_related("user", "course")
        if course_id:
            students = students.filter(course_id=course_id)

        existing = {}
        if course_id:
            existing = {
                a.student_id: a.status
                for a in Attendance.objects.filter(date=selected_date, student__course_id=course_id)
            }

        from courses.models import Course

        ctx["students"] = students
        ctx["selected_date"] = selected_date
        ctx["existing"] = existing
        ctx["status_choices"] = Attendance.Status.choices
        ctx["courses"] = Course.objects.filter(is_active=True)
        return ctx

    def post(self, request, *args, **kwargs):
        selected_date = request.POST.get("date")
        teacher_profile = request.user.teacher_profile
        student_ids = request.POST.getlist("student_id")

        for student_id in student_ids:
            status = request.POST.get(f"status_{student_id}")
            if not status:
                continue
            Attendance.objects.update_or_create(
                student_id=student_id,
                date=selected_date,
                defaults={"status": status, "teacher": teacher_profile},
            )

        messages.success(request, f"Attendance saved for {selected_date}.")
        return redirect(f"{request.path}?date={selected_date}")
