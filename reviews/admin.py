from django.contrib import admin
from .models import Testimonial

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("client_name", "rating", "is_active", "created_at")
    list_filter = ("is_active", "rating")
    list_editable = ("is_active",)
    search_fields = ("client_name", "message")