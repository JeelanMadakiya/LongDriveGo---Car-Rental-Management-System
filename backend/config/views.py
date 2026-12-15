"""Public-facing website views for LongDriveGo India (Week 1 foundation).

NOTE: Featured showcase vehicles and hub preview lists below are clearly marked
demonstration placeholders for the Week 1 homepage foundation. Live database-backed
catalog queries, booking workflows, and real-time availability will replace these
in subsequent milestones.
"""
from django.shortcuts import render


# Clearly separated Week 1 demonstration data (not live database inventory)
DEMO_FEATURED_VEHICLES = [
    {
        "name": "Honda City e:HEV ZX",
        "category": "Executive Sedan",
        "transmission": "Automatic",
        "fuel_type": "Hybrid",
        "seats": 5,
        "daily_rate": "3,499",
        "image_static": "images/car-sedan.jpg",
        "summary": "Quiet expressway refinement and hybrid efficiency suited for intercity business and airport transfers.",
    },
    {
        "name": "Mahindra XUV700 AX7",
        "category": "Premium SUV",
        "transmission": "Automatic",
        "fuel_type": "Diesel",
        "seats": 7,
        "daily_rate": "4,899",
        "image_static": "images/car-suv.jpg",
        "summary": "Commanding highway stability, spacious three-row comfort, and luggage capacity for long road trips across India.",
    },
    {
        "name": "Tata Nexon.ev Empowered+",
        "category": "Electric SUV",
        "transmission": "Automatic",
        "fuel_type": "Electric",
        "seats": 5,
        "daily_rate": "3,899",
        "image_static": "images/car-ev.jpg",
        "summary": "Zero-tailpipe-emission city and weekend driving with DC fast-charging readiness and calm cabin comfort.",
    },
]

DEMO_HUB_OPTIONS = [
    "Ahmedabad — SG Highway Mobility Hub",
    "Mumbai — CSMI Airport Terminal 2 Hub",
    "Bengaluru — Indiranagar Central Hub",
    "New Delhi — IGI Airport Aerocity Hub",
    "Pune — Koregaon Park Hub",
]

SERVICE_PILLARS = [
    {
        "icon": "shield-check",
        "title": "Documented Hub Handovers",
        "description": (
            "Every pickup and return follows a structured staff inspection covering exterior "
            "condition, fuel or battery level, and odometer readings—recorded against your booking."
        ),
    },
    {
        "icon": "map-pin",
        "title": "Multi-City Indian Hub Network",
        "description": (
            "Collect your vehicle from an airport or city-centre LongDriveGo hub and schedule "
            "drop-off at a convenient hub matching your itinerary and IST operating hours."
        ),
    },
    {
        "icon": "receipt",
        "title": "Transparent INR Daily Rates",
        "description": (
            "Clear per-day vehicle pricing in Indian Rupees (₹) with upfront booking totals "
            "before confirmation—designed without hidden counter surprises."
        ),
    },
    {
        "icon": "wrench",
        "title": "Highway-Ready Fleet Maintenance",
        "description": (
            "Vehicles rotate through scheduled mechanical and cleanliness checks before returning "
            "to active availability for city commutes and national highway drives."
        ),
    },
]

RENTAL_STEPS = [
    {
        "step": "01",
        "title": "Select Hubs & IST Schedule",
        "description": "Choose your Indian pickup and drop-off hubs along with preferred pickup and return dates.",
    },
    {
        "step": "02",
        "title": "Pick the Right Vehicle",
        "description": "Compare sedans, 7-seater SUVs, and EVs by seating, transmission, fuel type, and ₹ daily rate.",
    },
    {
        "step": "03",
        "title": "Verify & Confirm Booking",
        "description": "Review your trip summary and confirm your reservation securely through your LongDriveGo account.",
    },
    {
        "step": "04",
        "title": "Guided Hub Handover",
        "description": "Meet our hub staff for a quick digital condition, fuel, and kilometre log before setting off.",
    },
]

TRUST_STANDARDS = [
    {
        "icon": "file-check-2",
        "title": "Standardized Inspection Log",
        "description": "Pickup and return condition notes, fuel/charge readings, and odometer kilometres are logged systematically.",
    },
    {
        "icon": "lock",
        "title": "Hardened Security Architecture",
        "description": "Protected with memory-hard Scrypt password hashing, strict CSP/XSS headers, CSRF protection, and API rate limiting.",
    },
    {
        "icon": "clock",
        "title": "Published IST Hub Hours",
        "description": "Every rental hub publishes verified opening and closing times in IST plus direct contact numbers.",
    },
]


def home_view(request):
    """Render the LongDriveGo India public homepage foundation."""
    context = {
        "page_title": "LongDriveGo India — Modern Car Rental & Mobility Platform",
        "active_nav": "home",
        "demo_vehicles": DEMO_FEATURED_VEHICLES,
        "demo_hubs": DEMO_HUB_OPTIONS,
        "service_pillars": SERVICE_PILLARS,
        "rental_steps": RENTAL_STEPS,
        "trust_standards": TRUST_STANDARDS,
    }
    return render(request, "public/home.html", context)


def section_placeholder_view(request, section_key: str):
    """Clean Week 1 navigation target pages so header/footer links resolve cleanly."""
    pages = {
        "cars": {
            "page_title": "Explore Cars — LongDriveGo India",
            "active_nav": "cars",
            "eyebrow": "Fleet Catalog",
            "heading": "Explore the LongDriveGo India Fleet",
            "description": (
                "The vehicle catalog schema (web_cars) is live in PostgreSQL with INR daily pricing "
                "and RTO registration tracking. Interactive filtering and live availability connect next."
            ),
        },
        "hubs": {
            "page_title": "Rental Hubs — LongDriveGo India",
            "active_nav": "hubs",
            "eyebrow": "India Hub Network",
            "heading": "Pickup & Drop-Off Rental Hubs Across India",
            "description": (
                "Our hub location model (web_hubs) stores Indian hub addresses, cities, states, "
                "6-digit PIN codes, IST operating hours, and contact numbers."
            ),
        },
        "about": {
            "page_title": "About — LongDriveGo India",
            "active_nav": "about",
            "eyebrow": "Company",
            "heading": "Built for Reliable, Transparent Car Rentals in India",
            "description": (
                "LongDriveGo combines customer self-service reservations, structured hub handovers, "
                "and centralized fleet operations in one security-hardened Django platform."
            ),
        },
        "contact": {
            "page_title": "Contact — LongDriveGo India",
            "active_nav": "contact",
            "eyebrow": "Support",
            "heading": "Contact LongDriveGo India",
            "description": (
                "Need assistance with city hubs, corporate fleet partnerships, or upcoming bookings? "
                "Reach our India support team at support@longdrivego.in or +91 1800-120-0194."
            ),
        },
        "signin": {
            "page_title": "Sign In — LongDriveGo India",
            "active_nav": "signin",
            "eyebrow": "Customer & Staff Access",
            "heading": "Sign In to LongDriveGo",
            "description": (
                "Custom role-based authentication (users table) with memory-hard Scrypt password "
                "hashing is active in the backend. Full customer, staff, and admin portals connect next."
            ),
        },
        "register": {
            "page_title": "Register — LongDriveGo India",
            "active_nav": "register",
            "eyebrow": "Create Account",
            "heading": "Create Your LongDriveGo Account",
            "description": (
                "Customer registration backed by Django's hardened authentication stack and custom "
                "User model will be enabled in the authentication milestone."
            ),
        },
    }
    page_info = pages.get(section_key, pages["cars"])
    return render(request, "public/module_preview.html", page_info)
