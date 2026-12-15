"""Rental pickup and drop-off hub model (web_hubs) for LongDriveGo India."""
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.db import models
from django.db.models import CheckConstraint, F, Index, Q, UniqueConstraint

INDIAN_PIN_VALIDATOR = RegexValidator(
    regex=r"^[1-9]\d{5}$",
    message="Enter a valid 6-digit Indian PIN code (e.g. 380015).",
)


class Hub(models.Model):
    """Stores physical rental pickup and drop-off locations and IST operating hours."""

    name = models.CharField(max_length=150)
    address = models.TextField()
    city = models.CharField(max_length=100, db_index=True)
    state = models.CharField(max_length=100, db_index=True)
    postal_code = models.CharField(
        max_length=20,
        validators=[INDIAN_PIN_VALIDATOR],
        help_text="6-digit Indian PIN code.",
    )
    contact_number = models.CharField(max_length=20)
    opening_time = models.TimeField()
    closing_time = models.TimeField()
    is_active = models.BooleanField(default=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "web_hubs"
        ordering = ["city", "name"]
        verbose_name = "Rental Hub"
        verbose_name_plural = "Rental Hubs"
        indexes = [
            Index(fields=["city", "is_active"], name="web_hubs_city_active_idx"),
        ]
        constraints = [
            UniqueConstraint(
                fields=["name", "city"],
                name="web_hubs_unique_name_per_city",
            ),
            CheckConstraint(
                condition=Q(closing_time__gt=F("opening_time")),
                name="web_hubs_closing_after_opening",
            ),
        ]

    def clean(self) -> None:
        super().clean()
        if self.opening_time and self.closing_time and self.closing_time <= self.opening_time:
            raise ValidationError({"closing_time": "Closing time must be later than opening time."})

    def __str__(self) -> str:
        return f"{self.name} — {self.city}, {self.state}"
