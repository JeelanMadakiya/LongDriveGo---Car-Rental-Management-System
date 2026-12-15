from django.contrib import admin

from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "car",
        "pickup_hub",
        "dropoff_hub",
        "pickup_datetime",
        "return_datetime",
        "total_amount",
        "booking_status",
        "payment_status",
        "created_at",
    )
    list_filter = ("booking_status", "payment_status", "pickup_hub", "dropoff_hub")
    search_fields = (
        "user__username",
        "user__email",
        "car__name",
        "car__registration_number",
        "pickup_hub__name",
        "dropoff_hub__name",
    )
    ordering = ("-created_at",)
    readonly_fields = ("created_at", "updated_at")
    autocomplete_fields = ("user", "car", "pickup_hub", "dropoff_hub")
