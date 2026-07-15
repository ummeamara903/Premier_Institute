from django.contrib import admin

from .models import Admission


@admin.register(Admission)
class AdmissionAdmin(admin.ModelAdmin):
    list_display = ("full_name", "course", "phone", "status", "applied_at")
    list_filter = ("status", "course")
    search_fields = ("full_name", "cnic", "phone", "email")
    list_editable = ("status",)
