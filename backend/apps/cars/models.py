"""Rental vehicle model (web_cars) for LongDriveGo."""
from decimal import Decimal

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import CheckConstraint, Index, Q


class Car(models.Model):
    """Stores rental vehicle specifications, pricing, and availability status."""

    class Category(models.TextChoices):
        SEDAN = "sedan", "Sedan"
        SUV = "suv", "SUV"
        HATCHBACK = "hatchback", "Hatchback"
        LUXURY = "luxury", "Luxury"
        ELECTRIC = "electric", "Electric"
        MPV = "mpv", "MPV"

    class Transmission(models.TextChoices):
        AUTOMATIC = "automatic", "Automatic"
        MANUAL = "manual", "Manual"

    class FuelType(models.TextChoices):
        PETROL = "petrol", "Petrol"
        DIESEL = "diesel", "Diesel"
        HYBRID = "hybrid", "Hybrid"
        ELECTRIC = "electric", "Electric"

    class AvailabilityStatus(models.TextChoices):
        AVAILABLE = "available", "Available"
        BOOKED = "booked", "Booked"
        MAINTENANCE = "maintenance", "In Maintenance"
        INACTIVE = "inactive", "Inactive"

    name = models.CharField(max_length=150)
    brand = models.CharField(max_length=100, db_index=True)
    model = models.CharField(max_length=100)
    registration_number = models.CharField(
        max_length=30,
        unique=True,
        help_text="Indian RTO registration number (e.g. GJ-01-LD-2026).",
    )
    category = models.CharField(
        max_length=30,
        choices=Category.choices,
        db_index=True,
    )
    transmission = models.CharField(
        max_length=20,
        choices=Transmission.choices,
    )
    fuel_type = models.CharField(
        max_length=20,
        choices=FuelType.choices,
    )
    seating_capacity = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(15)],
    )
    price_per_day = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
        help_text="Daily rental tariff in Indian Rupees (INR).",
    )
    description = models.TextField(blank=True, default="")
    image = models.ImageField(upload_to="cars/", blank=True, null=True)
    availability_status = models.CharField(
        max_length=20,
        choices=AvailabilityStatus.choices,
        default=AvailabilityStatus.AVAILABLE,
        db_index=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "web_cars"
        ordering = ["brand", "model", "name"]
        verbose_name = "Vehicle"
        verbose_name_plural = "Vehicles"
        indexes = [
            Index(fields=["category", "availability_status"], name="web_cars_cat_status_idx"),
            Index(fields=["brand", "model"], name="web_cars_brand_model_idx"),
            Index(fields=["price_per_day"], name="web_cars_price_idx"),
        ]
        constraints = [
            CheckConstraint(
                condition=Q(price_per_day__gt=Decimal("0.00")),
                name="web_cars_price_per_day_gt_zero",
            ),
            CheckConstraint(
                condition=Q(seating_capacity__gte=1, seating_capacity__lte=15),
                name="web_cars_valid_seating_capacity",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.brand} {self.model} ({self.registration_number})"
