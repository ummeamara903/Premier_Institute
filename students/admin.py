from django.contrib import admin

from .models import StudentProfile


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ("roll_number", "user", "course", "gender", "admission_date")
    list_filter = ("course", "gender")
    search_fields = ("roll_number", "user__first_name", "user__last_name")
