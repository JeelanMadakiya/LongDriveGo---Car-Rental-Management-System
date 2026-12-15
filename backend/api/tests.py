"""Comprehensive Week 1 verification test suite for LongDriveGo India.

Covers:
- API health-check endpoint (/api/health/) and security headers
- Security hardening (CSP, X-Frame-Options, nosniff, Permissions-Policy, Scrypt hashing, cookie flags, DRF throttling)
- Public homepage and navigation routes (India localization: INR ₹, Indian hubs, IST)
- PostgreSQL table names and model registrations
- All 6 required ForeignKey relationships
- Database constraints and Indian input validators (6-digit PIN, +91 mobile)
"""
from datetime import time, timedelta
from decimal import Decimal

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.bookings.models import Booking
from apps.cars.models import Car
from apps.handovers.models import Handover
from apps.hubs.models import Hub

User = get_user_model()


class HealthCheckAPITest(TestCase):
    """Verify GET /api/health and GET /api/health/ return valid JSON status ok."""

    def test_health_endpoint_returns_ok_json(self):
        for url in ["/api/health", "/api/health/"]:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response["Content-Type"], "application/json")
            self.assertEqual(response.json(), {"status": "ok"})


class SecurityHardeningTest(TestCase):
    """Verify OWASP-aligned HTTP security headers, cookie flags, Scrypt hashing, and API throttling."""

    def test_security_headers_present_on_homepage_and_api(self):
        for url in [reverse("home"), "/api/health", "/api/health/"]:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response["X-Frame-Options"], "DENY")
            self.assertEqual(response["X-Content-Type-Options"], "nosniff")
            self.assertEqual(response["Referrer-Policy"], "strict-origin-when-cross-origin")
            self.assertEqual(response["Cross-Origin-Resource-Policy"], "same-origin")
            self.assertIn("default-src 'self'", response["Content-Security-Policy"])
            self.assertIn("frame-ancestors 'none'", response["Content-Security-Policy"])
            self.assertIn("camera=()", response["Permissions-Policy"])

    def test_cookie_and_throttle_security_settings(self):
        self.assertTrue(settings.SESSION_COOKIE_HTTPONLY)
        self.assertTrue(settings.CSRF_COOKIE_HTTPONLY)
        self.assertEqual(settings.SESSION_COOKIE_SAMESITE, "Lax")
        self.assertEqual(settings.CSRF_COOKIE_SAMESITE, "Lax")
        self.assertIn("ScryptPasswordHasher", settings.PASSWORD_HASHERS[0])
        self.assertIn(
            "rest_framework.throttling.AnonRateThrottle",
            settings.REST_FRAMEWORK["DEFAULT_THROTTLE_CLASSES"],
        )

    def test_india_timezone_and_currency_settings(self):
        self.assertEqual(settings.TIME_ZONE, "Asia/Kolkata")
        self.assertEqual(settings.DEFAULT_CURRENCY_CODE, "INR")
        self.assertEqual(settings.DEFAULT_CURRENCY_SYMBOL, "₹")


class PublicWebsiteViewsTest(TestCase):
    """Verify homepage and navigation pages render cleanly with India localization and assets."""

    def test_homepage_renders_required_sections_and_india_content(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode("utf-8")

        for expected in [
            "LongDrive",
            "Explore Cars",
            "Rental Hubs",
            "About",
            "Contact",
            "Sign In",
            "Register",
            "Book a Car",
            "Search Vehicles by Hub",
            "Ahmedabad",
            "Mumbai",
            "Bengaluru",
            "Honda City e:HEV ZX",
            "Mahindra XUV700 AX7",
            "Tata Nexon.ev Empowered+",
            "&#8377;3,499",
            "support@longdrivego.in",
            "+91 1800-120-0194",
            "Featured Fleet Preview",
            "Demonstration Showcase Data",
            "Why LongDriveGo",
            "Rental Process",
            "Operational Standards",
            "/static/css/output.css",
            "/static/js/main.js",
            "/static/images/hero-car.jpg",
        ]:
            self.assertIn(expected, html)

    def test_public_navigation_routes_resolve(self):
        for route_name in ["explore-cars", "rental-hubs", "about", "contact", "sign-in", "register"]:
            response = self.client.get(reverse(route_name))
            self.assertEqual(response.status_code, 200)


class DatabaseSchemaAndRelationshipsTest(TestCase):
    """Verify PostgreSQL tables, Scrypt passwords, constraints, Indian validators, and all 6 FK relationships."""

    def setUp(self):
        self.customer = User.objects.create_user(
            username="driver_aarav",
            email="aarav@longdrivego.in",
            password="StrongIndiaPassword#2026!",
            first_name="Aarav",
            last_name="Shah",
            phone_number="+91-9825012345",
            role=User.Role.CUSTOMER,
        )
        self.staff_user = User.objects.create_user(
            username="staff_priya",
            email="priya@longdrivego.in",
            password="StaffIndiaPassword#2026!",
            first_name="Priya",
            last_name="Patel",
            phone_number="+91-9879012345",
            role=User.Role.STAFF,
        )
        self.car = Car.objects.create(
            name="Honda City e:HEV ZX",
            brand="Honda",
            model="City e:HEV",
            registration_number="GJ-01-LD-2026",
            category=Car.Category.SEDAN,
            transmission=Car.Transmission.AUTOMATIC,
            fuel_type=Car.FuelType.HYBRID,
            seating_capacity=5,
            price_per_day=Decimal("3499.00"),
            description="Executive hybrid sedan configured for Indian expressways.",
            availability_status=Car.AvailabilityStatus.AVAILABLE,
        )
        self.hub_ahmedabad = Hub.objects.create(
            name="SG Highway Mobility Hub",
            address="Plot 42, SG Highway, Bodakdev",
            city="Ahmedabad",
            state="Gujarat",
            postal_code="380054",
            contact_number="+91-79-40001234",
            opening_time=time(7, 0),
            closing_time=time(22, 30),
            is_active=True,
        )
        self.hub_mumbai = Hub.objects.create(
            name="CSMI Airport Terminal 2 Hub",
            address="Level P4, Sahar Road, Andheri East",
            city="Mumbai",
            state="Maharashtra",
            postal_code="400099",
            contact_number="+91-22-40005678",
            opening_time=time(6, 0),
            closing_time=time(23, 30),
            is_active=True,
        )

    def test_table_names_match_specification(self):
        self.assertEqual(User._meta.db_table, "users")
        self.assertEqual(Car._meta.db_table, "web_cars")
        self.assertEqual(Hub._meta.db_table, "web_hubs")
        self.assertEqual(Booking._meta.db_table, "web_bookings")
        self.assertEqual(Handover._meta.db_table, "web_handovers")

    def test_passwords_use_memory_hard_scrypt_hashing(self):
        self.assertNotEqual(self.customer.password, "StrongIndiaPassword#2026!")
        self.assertTrue(self.customer.password.startswith("scrypt$"))
        self.assertTrue(self.customer.check_password("StrongIndiaPassword#2026!"))

    def test_indian_pin_and_phone_validators(self):
        bad_hub = Hub(
            name="Invalid Hub",
            address="Test Road",
            city="Surat",
            state="Gujarat",
            postal_code="0123",  # Invalid Indian PIN
            contact_number="+91-9825011111",
            opening_time=time(8, 0),
            closing_time=time(20, 0),
        )
        with self.assertRaises(ValidationError):
            bad_hub.full_clean()

        bad_user = User(
            username="bad_phone_user",
            email="badphone@longdrivego.in",
            phone_number="12345",  # Invalid Indian mobile
        )
        with self.assertRaises(ValidationError):
            bad_user.full_clean()

    def test_all_six_foreign_key_relationships(self):
        now = timezone.now()

        booking_one = Booking.objects.create(
            user=self.customer,
            car=self.car,
            pickup_hub=self.hub_ahmedabad,
            dropoff_hub=self.hub_mumbai,
            pickup_datetime=now + timedelta(days=1),
            return_datetime=now + timedelta(days=3),
            total_amount=Decimal("6998.00"),
            booking_status=Booking.BookingStatus.CONFIRMED,
            payment_status=Booking.PaymentStatus.PAID,
        )
        booking_two = Booking.objects.create(
            user=self.customer,
            car=self.car,
            pickup_hub=self.hub_ahmedabad,
            dropoff_hub=self.hub_mumbai,
            pickup_datetime=now + timedelta(days=6),
            return_datetime=now + timedelta(days=9),
            total_amount=Decimal("10497.00"),
            booking_status=Booking.BookingStatus.PENDING,
            payment_status=Booking.PaymentStatus.UNPAID,
        )

        # 1. One user -> multiple bookings
        self.assertEqual(self.customer.bookings.count(), 2)
        # 2. One car -> multiple bookings
        self.assertEqual(self.car.bookings.count(), 2)
        # 3. One hub -> multiple pickup bookings
        self.assertEqual(self.hub_ahmedabad.pickup_bookings.count(), 2)
        # 4. One hub -> multiple drop-off bookings
        self.assertEqual(self.hub_mumbai.dropoff_bookings.count(), 2)

        # 5. One booking -> multiple handovers (pickup & return)
        # 6. One staff user -> multiple handovers
        Handover.objects.create(
            booking=booking_one,
            staff=self.staff_user,
            handover_type=Handover.HandoverType.PICKUP,
            vehicle_condition=Handover.VehicleCondition.EXCELLENT,
            fuel_level=100,
            odometer_reading=12450,
            notes="Full tank, clean exterior, FASTag active.",
            handover_datetime=now + timedelta(days=1),
        )
        Handover.objects.create(
            booking=booking_one,
            staff=self.staff_user,
            handover_type=Handover.HandoverType.RETURN,
            vehicle_condition=Handover.VehicleCondition.EXCELLENT,
            fuel_level=95,
            odometer_reading=12980,
            notes="Returned on time in Mumbai with no damage.",
            handover_datetime=now + timedelta(days=3),
        )

        self.assertEqual(booking_one.handovers.count(), 2)
        self.assertEqual(self.staff_user.performed_handovers.count(), 2)
        self.assertIn(booking_two, list(self.customer.bookings.all()))

    def test_database_constraints_prevent_invalid_records(self):
        now = timezone.now()

        # Booking return_datetime must be after pickup_datetime
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Booking.objects.create(
                    user=self.customer,
                    car=self.car,
                    pickup_hub=self.hub_ahmedabad,
                    dropoff_hub=self.hub_mumbai,
                    pickup_datetime=now + timedelta(days=5),
                    return_datetime=now + timedelta(days=4),
                    total_amount=Decimal("3499.00"),
                )

        # Car price_per_day must be > 0
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Car.objects.create(
                    name="Invalid Zero Price Car",
                    brand="Test",
                    model="Zero",
                    registration_number="MH-01-XX-0000",
                    category=Car.Category.HATCHBACK,
                    transmission=Car.Transmission.MANUAL,
                    fuel_type=Car.FuelType.PETROL,
                    seating_capacity=4,
                    price_per_day=Decimal("0.00"),
                )

        # Handover clean() rejects non-staff users
        booking = Booking.objects.create(
            user=self.customer,
            car=self.car,
            pickup_hub=self.hub_ahmedabad,
            dropoff_hub=self.hub_mumbai,
            pickup_datetime=now + timedelta(days=2),
            return_datetime=now + timedelta(days=4),
            total_amount=Decimal("6998.00"),
        )
        invalid_handover = Handover(
            booking=booking,
            staff=self.customer,
            handover_type=Handover.HandoverType.PICKUP,
            vehicle_condition=Handover.VehicleCondition.GOOD,
            fuel_level=90,
            odometer_reading=15000,
            handover_datetime=now + timedelta(days=2),
        )
        with self.assertRaises(ValidationError):
            invalid_handover.clean()
