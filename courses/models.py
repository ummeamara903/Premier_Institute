from django.db import models
from django.utils.text import slugify


class Course(models.Model):
    class Category(models.TextChoices):
        MEDICAL_TECHNOLOGY = "MEDICAL_TECHNOLOGY", "Medical Technology"
        NURSING = "NURSING", "Nursing"
        ALLIED_HEALTH = "ALLIED_HEALTH", "Allied Health Sciences"
        INFORMATION_TECHNOLOGY = "INFORMATION_TECHNOLOGY", "Information Technology"
        GRAPHIC_DESIGNING = "GRAPHIC_DESIGNING", "Graphic Designing"
        HOSPITALITY_TOURISM = "HOSPITALITY_TOURISM", "Hospitality & Tourism"
        MEDIA_PRODUCTION = "MEDIA_PRODUCTION", "Media Production"

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    category = models.CharField(max_length=30, choices=Category.choices)
    duration = models.CharField(max_length=50, help_text="e.g. 2 Years")
    eligibility = models.CharField(max_length=255, blank=True, help_text="e.g. Matric with Science")
    description = models.TextField()
    image = models.ImageField(upload_to="courses/")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["category", "title"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
