"""Vehicle pickup and return handover model (web_handovers) for LongDriveGo."""
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import CheckConstraint, Index, Q, UniqueConstraint


class Handover(models.Model):
    """Tracks physical vehicle pickup and return inspections performed by staff."""

    class HandoverType(models.TextChoices):
        PICKUP = "pickup", "Pickup"
        RETURN = "return", "Return"

    class VehicleCondition(models.TextChoices):
        EXCELLENT = "excellent", "Excellent"
        GOOD = "good", "Good"
        FAIR = "fair", "Fair"
        DAMAGED = "damaged", "Damaged"

    booking = models.ForeignKey(
        "bookings.Booking",
        on_delete=models.PROTECT,
        related_name="handovers",
    )
    staff = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="performed_handovers",
        limit_choices_to={"role__in": ["staff", "admin"]},
    )
    handover_type = models.CharField(
        max_length=20,
        choices=HandoverType.choices,
        db_index=True,
    )
    vehicle_condition = models.CharField(
        max_length=30,
        choices=VehicleCondition.choices,
    )
    fuel_level = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Fuel tank or battery charge percentage (0-100).",
    )
    odometer_reading = models.PositiveIntegerField(
        help_text="Odometer reading in kilometers at time of handover.",
    )
    notes = models.TextField(blank=True, default="")
    handover_datetime = models.DateTimeField(db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "web_handovers"
        ordering = ["-handover_datetime"]
        verbose_name = "Vehicle Handover"
        verbose_name_plural = "Vehicle Handovers"
        indexes = [
            Index(fields=["booking", "handover_type"], name="web_handovers_booking_type_idx"),
            Index(fields=["staff", "handover_datetime"], name="web_handovers_staff_dt_idx"),
        ]
        constraints = [
            UniqueConstraint(
                fields=["booking", "handover_type"],
                name="web_handovers_unique_type_per_booking",
            ),
            CheckConstraint(
                condition=Q(fuel_level__gte=0, fuel_level__lte=100),
                name="web_handovers_fuel_level_0_100",
            ),
        ]

    def clean(self) -> None:
        super().clean()
        if self.staff_id and self.staff.role not in {"staff", "admin"}:
            raise ValidationError(
                {"staff": "Only users with the 'staff' or 'admin' role can perform vehicle handovers."}
            )

    def __str__(self) -> str:
        return (
            f"{self.get_handover_type_display()} Handover — "
            f"Booking #{self.booking_id} by {self.staff.username}"
        )
