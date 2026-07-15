from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ("username", "first_name", "last_name", "email", "role", "is_active")
    list_filter = ("role", "is_active")
    fieldsets = UserAdmin.fieldsets + (
        ("Role & Contact", {"fields": ("role", "phone", "profile_picture")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Role & Contact", {"fields": ("role", "phone", "profile_picture")}),
    )
