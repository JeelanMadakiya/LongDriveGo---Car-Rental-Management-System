from django.contrib import admin

from .models import Hub


@admin.register(Hub)
class HubAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "city",
        "state",
        "postal_code",
        "contact_number",
        "opening_time",
        "closing_time",
        "is_active",
    )
    list_filter = ("is_active", "state", "city")
    search_fields = ("name", "address", "city", "state", "postal_code", "contact_number")
    ordering = ("city", "name")
    readonly_fields = ("created_at", "updated_at")
