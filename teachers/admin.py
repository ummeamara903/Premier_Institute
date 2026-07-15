from django.contrib import admin

from .models import TeacherProfile


@admin.register(TeacherProfile)
class TeacherProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "designation", "department", "joined_date")
    list_filter = ("department",)
    search_fields = ("user__first_name", "user__last_name")
