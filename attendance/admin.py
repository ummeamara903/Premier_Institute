from django.contrib import admin

from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ("student", "teacher", "date", "status")
    list_filter = ("status", "date")
    search_fields = ("student__roll_number", "student__user__first_name")
