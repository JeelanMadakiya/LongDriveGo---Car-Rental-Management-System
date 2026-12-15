from django.contrib import admin

from .models import Car


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "brand",
        "model",
        "registration_number",
        "category",
        "transmission",
        "fuel_type",
        "seating_capacity",
        "price_per_day",
        "availability_status",
        "updated_at",
    )
    list_filter = ("category", "transmission", "fuel_type", "availability_status", "brand")
    search_fields = ("name", "brand", "model", "registration_number")
    ordering = ("brand", "model")
    readonly_fields = ("created_at", "updated_at")
