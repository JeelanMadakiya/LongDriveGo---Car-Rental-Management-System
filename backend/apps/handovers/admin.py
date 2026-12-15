from django.contrib import admin

from .models import Handover


@admin.register(Handover)
class HandoverAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "booking",
        "staff",
        "handover_type",
        "vehicle_condition",
        "fuel_level",
        "odometer_reading",
        "handover_datetime",
        "created_at",
    )
    list_filter = ("handover_type", "vehicle_condition", "handover_datetime")
    search_fields = ("booking__id", "staff__username", "staff__email", "notes")
    ordering = ("-handover_datetime",)
    readonly_fields = ("created_at",)
    autocomplete_fields = ("booking", "staff")
