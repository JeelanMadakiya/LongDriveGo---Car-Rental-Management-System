"""Vehicle booking reservation model (web_bookings) for LongDriveGo."""
from decimal import Decimal

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import CheckConstraint, F, Index, Q


class Booking(models.Model):
    """Manages customer vehicle reservations across pickup and drop-off hubs."""

    class BookingStatus(models.TextChoices):
        PENDING = "pending", "Pending"
        CONFIRMED = "confirmed", "Confirmed"
        ACTIVE = "active", "Active"
        COMPLETED = "completed", "Completed"
        CANCELLED = "cancelled", "Cancelled"

    class PaymentStatus(models.TextChoices):
        UNPAID = "unpaid", "Unpaid"
        AUTHORIZED = "authorized", "Authorized"
        PAID = "paid", "Paid"
        REFUNDED = "refunded", "Refunded"
        FAILED = "failed", "Failed"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="bookings",
    )
    car = models.ForeignKey(
        "cars.Car",
        on_delete=models.PROTECT,
        related_name="bookings",
    )
    pickup_hub = models.ForeignKey(
        "hubs.Hub",
        on_delete=models.PROTECT,
        related_name="pickup_bookings",
    )
    dropoff_hub = models.ForeignKey(
        "hubs.Hub",
        on_delete=models.PROTECT,
        related_name="dropoff_bookings",
    )
    pickup_datetime = models.DateTimeField(db_index=True)
    return_datetime = models.DateTimeField(db_index=True)
    total_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
        help_text="Total booking amount in Indian Rupees (INR).",
    )
    booking_status = models.CharField(
        max_length=20,
        choices=BookingStatus.choices,
        default=BookingStatus.PENDING,
        db_index=True,
    )
    payment_status = models.CharField(
        max_length=20,
        choices=PaymentStatus.choices,
        default=PaymentStatus.UNPAID,
        db_index=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "web_bookings"
        ordering = ["-created_at"]
        verbose_name = "Booking"
        verbose_name_plural = "Bookings"
        indexes = [
            Index(fields=["user", "booking_status"], name="web_bookings_user_status_idx"),
            Index(
                fields=["car", "pickup_datetime", "return_datetime"],
                name="web_bookings_car_window_idx",
            ),
            Index(fields=["pickup_hub", "pickup_datetime"], name="web_bookings_pickup_hub_idx"),
            Index(fields=["dropoff_hub", "return_datetime"], name="web_bookings_dropoff_hub_idx"),
        ]
        constraints = [
            CheckConstraint(
                condition=Q(return_datetime__gt=F("pickup_datetime")),
                name="web_bookings_return_after_pickup",
            ),
            CheckConstraint(
                condition=Q(total_amount__gte=Decimal("0.00")),
                name="web_bookings_non_negative_total",
            ),
        ]

    def clean(self) -> None:
        super().clean()
        if (
            self.pickup_datetime
            and self.return_datetime
            and self.return_datetime <= self.pickup_datetime
        ):
            raise ValidationError(
                {"return_datetime": "Return date and time must be later than pickup date and time."}
            )

    def __str__(self) -> str:
        return (
            f"Booking #{self.pk or 'New'} — {self.user.username} / "
            f"{self.car.registration_number} ({self.get_booking_status_display()})"
        )
