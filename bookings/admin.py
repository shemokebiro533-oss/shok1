from django.contrib import admin
from .models import Service, Booking

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "duration", "order", "is_active")
    list_editable = ("price", "order", "is_active")

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "service", "preferred_date", "preferred_time", "status", "created_at")
    list_filter = ("status", "service")
    search_fields = ("name", "email", "phone")
    list_editable = ("status",)
    readonly_fields = ("created_at",)