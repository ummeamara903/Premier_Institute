from django.contrib import admin

from .models import Course


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "duration", "is_active")
    list_filter = ("category", "is_active")
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title",)
