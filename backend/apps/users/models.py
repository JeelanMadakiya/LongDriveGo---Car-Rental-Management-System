"""Custom User model for LongDriveGo customers, staff, and administrators."""
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.db import models
from django.db.models import CheckConstraint, Index, Q

INDIAN_PHONE_VALIDATOR = RegexValidator(
    regex=r"^(\+91[\-\s]?)?[6-9]\d{9}$",
    message="Enter a valid Indian mobile number (e.g. +91-9876543210 or 9876543210).",
)


class User(AbstractUser):
    """Platform account storing customers, handover staff, and administrators."""

    class Role(models.TextChoices):
        CUSTOMER = "customer", "Customer"
        STAFF = "staff", "Staff"
        ADMIN = "admin", "Administrator"

    email = models.EmailField(unique=True, db_index=True)
    phone_number = models.CharField(
        max_length=20,
        blank=True,
        default="",
        db_index=True,
        validators=[INDIAN_PHONE_VALIDATOR],
        help_text="Indian mobile number (+91-XXXXXXXXXX or 10 digits).",
    )
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CUSTOMER,
        db_index=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "users"
        ordering = ["-created_at"]
        verbose_name = "User"
        verbose_name_plural = "Users"
        indexes = [
            Index(fields=["role", "is_active"], name="users_role_active_idx"),
        ]
        constraints = [
            CheckConstraint(
                condition=Q(role__in=["customer", "staff", "admin"]),
                name="users_valid_role",
            ),
        ]

    @property
    def is_staff_member(self) -> bool:
        return self.role in {self.Role.STAFF, self.Role.ADMIN}

    def __str__(self) -> str:
        display_name = self.get_full_name().strip() or self.username
        return f"{display_name} ({self.get_role_display()})"
