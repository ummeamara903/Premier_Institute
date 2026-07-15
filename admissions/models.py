from django.db import models

from courses.models import Course


class Admission(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        APPROVED = "APPROVED", "Approved"
        REJECTED = "REJECTED", "Rejected"

    class Gender(models.TextChoices):
        MALE = "MALE", "Male"
        FEMALE = "FEMALE", "Female"
        OTHER = "OTHER", "Other"

    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="admissions")
    full_name = models.CharField(max_length=150)
    father_name = models.CharField(max_length=150, blank=True)
    cnic = models.CharField(max_length=20, blank=True)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    gender = models.CharField(max_length=10, choices=Gender.choices, blank=True)
    address = models.CharField(max_length=255, blank=True)
    previous_qualification = models.CharField(max_length=200, blank=True)
    profile_photo = models.ImageField(upload_to="admissions/photos/", blank=True, null=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-applied_at"]

    def __str__(self):
        return f"{self.full_name} - {self.course.title} ({self.get_status_display()})"
