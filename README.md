# LongDriveGo — Car Rental Management System

**LongDriveGo** is a full-stack, commercial-grade car rental management platform built with **Django**, **Django REST Framework**, **PostgreSQL**, and **Tailwind CSS**.

It is engineered around four cohesive platform modules—a public customer storefront, customer booking portal, staff handover operations desk, and platform administrator console—sharing a unified PostgreSQL data model and design system.

---

## Features (Week 1 Foundation)

- **Modular Full-Stack Architecture**: Clean separation across five frontend modules (`web/`) and five Django domain apps (`backend/apps/`) plus a dedicated REST API layer (`backend/api/`).
- **Commercial Brand & Design System**: Custom Tailwind CSS theme using the LongDriveGo color system (`#0E4D47` Primary Navy/Teal, `#8C6A1F` Gold, `#B4552B` Rust, `#F7F7F4` Stone Background) and consistent Lucide-geometry SVG icons.
- **Responsive Public Website**: Sticky header with mobile drawer, editorial hero banner, hub-and-date search UI with client-side validation, demonstration featured fleet showcase, service pillars, 4-step rental process, operational trust standards, and structured footer.
- **PostgreSQL Database Architecture**: Five normalized, constrained Django ORM models (`users`, `web_cars`, `web_hubs`, `web_bookings`, `web_handovers`) with timezone-aware timestamps, decimal pricing, foreign-key integrity (`PROTECT`), check constraints, and composite indexes.
- **REST API Foundation**: Independent JSON health-check endpoint (`GET /api/health` and `GET /api/health/`) powered by Django REST Framework.
- **India Localization**: Configured for `Asia/Kolkata` (IST), Indian Rupee (`₹` / INR) tariffs, Indian city hubs (Ahmedabad, Mumbai, Bengaluru, New Delhi, Pune), 6-digit PIN code validation, `+91` mobile number validation, and RTO vehicle registration tracking.
- **Defense-in-Depth Security Hardening**: Memory-hard Scrypt password hashing, custom `SecurityHeadersMiddleware` (`Content-Security-Policy`, `Permissions-Policy`, `Cross-Origin-Resource-Policy`), `X-Frame-Options: DENY`, `HttpOnly`/`SameSite` cookies, DRF API rate limiting, 5 MB payload limits, configurable admin URL, and automatic HTTPS/HSTS enforcement when `DJANGO_DEBUG=False`.
- **Security & Configuration Hygiene**: Environment-driven secrets and database credentials via `.env` (gitignored), custom Django `AbstractUser` with hashed passwords, and zero hardcoded credentials.

---

## Technology Stack

| Layer | Technology |
| --- | --- |
| **Backend Framework** | Python 3.x, Django 6.1, Django REST Framework 3.18 |
| **Database** | PostgreSQL 17 (`psycopg` v3 binary driver) |
| **Frontend Templates** | HTML5, Django Template Engine, Vanilla JavaScript |
| **Styling** | Tailwind CSS v3 (compiled to `static/css/output.css`) |
| **Media Handling** | Pillow (`ImageField` support for fleet imagery) |
| **Configuration** | `python-dotenv` (`.env` / `.env.example`) |
| **Version Control** | Git & GitHub (`web/core-setup` → `develop`) |

---

## Architecture & Structural Adaptation

Django discovers Python packages cleanly when apps live inside a dedicated `backend/` package root, while templates and static assets are resolved via `TEMPLATES['DIRS']` and `STATICFILES_DIRS`. To honor both Django conventions and the modular five-portal frontend layout:

- **`backend/`** houses `config/` (settings, URLs, WSGI/ASGI, public views), `apps/` (`users`, `cars`, `hubs`, `bookings`, `handovers`), `api/` (DRF endpoints), and `backend/manage.py`.
- A thin root-level **`manage.py`** delegates directly to `backend/manage.py`, so `python manage.py <command>` works seamlessly from the repository root or from `backend/`.
- **`templates/`** contains the master layout shell (`base/base.html`), site-wide chrome (`components/header.html`, `components/footer.html`), and route entry pages (`public/home.html`, `public/module_preview.html`).
- **`web/`** is registered as a first-class Django template directory and Tailwind content root, organizing the five frontend modules cleanly:
  - `web/public-website/` — Homepage sections (`hero.html`, `featured_fleet.html`, `why_choose.html`, `rental_process.html`, `trust_section.html`)
  - `web/shared-ui/` — Reusable UI primitives (`icon.html`, `button.html`, `alert.html`, `section_heading.html`, `loading_state.html`)
  - `web/user-panel/` — Customer booking portal base layout
  - `web/staff-panel/` — Staff handover operations desk base layout
  - `web/web-admin/` — Platform administrator console base layout

---

## Folder Structure

```text
LongDriveGo/
├── backend/
│   ├── api/
│   │   ├── apps.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── apps/
│   │   ├── bookings/        # web_bookings model, admin, migrations
│   │   ├── cars/            # web_cars model, admin, migrations
│   │   ├── handovers/       # web_handovers model, admin, migrations
│   │   ├── hubs/            # web_hubs model, admin, migrations
│   │   └── users/           # Custom User model (users), admin, migrations
│   ├── config/
│   │   ├── asgi.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── views.py
│   │   └── wsgi.py
│   └── manage.py
├── web/
│   ├── public-website/      # Modular public homepage sections
│   ├── shared-ui/           # Shared buttons, alerts, headings, Lucide icons, spinners
│   ├── staff-panel/         # Staff handover portal layout foundation
│   ├── user-panel/          # Customer portal layout foundation
│   └── web-admin/           # Admin portal layout foundation
├── templates/
│   ├── base/                # base.html master template
│   ├── components/          # header.html, footer.html
│   └── public/              # home.html, module_preview.html
├── static/
│   ├── css/                 # input.css (Tailwind source) & output.css (compiled)
│   ├── images/              # Brand logo mark & automotive visual assets
│   └── js/                  # main.js (mobile nav, search validation, alerts)
├── media/                   # User/admin uploaded vehicle photos (.gitkeep tracked)
├── manage.py                # Root wrapper delegating to backend/manage.py
├── package.json             # Tailwind CSS build scripts
├── tailwind.config.js       # Brand colors, typography, and content paths
├── requirements.txt         # Pinned Python dependencies
├── .env.example             # Environment variable template
├── .gitignore
└── README.md
```

---

## Database Schema (PostgreSQL)

All five initial domain tables are managed via Django ORM migrations in PostgreSQL:

### 1. `users` (`apps.users.models.User`)
Custom Django `AbstractUser` storing customers, handover staff, and administrators. Passwords are stored exclusively via Django's cryptographic password hashers.
- **Fields**: `id`, `username` (unique), `email` (unique, indexed), `password` (hashed), `first_name`, `last_name`, `phone_number`, `role` (`customer` | `staff` | `admin`), `is_active`, `created_at`, `updated_at`.
- **Constraints & Indexes**: Check constraint on valid `role`; composite index on `(role, is_active)`.

### 2. `web_cars` (`apps.cars.models.Car`)
Stores fleet inventory specifications, daily pricing, photography, and operational availability.
- **Fields**: `id`, `name`, `brand`, `model`, `registration_number` (unique), `category`, `transmission`, `fuel_type`, `seating_capacity`, `price_per_day` (`DecimalField(10, 2)`), `description`, `image` (`ImageField`), `availability_status`, `created_at`, `updated_at`.
- **Constraints & Indexes**: `price_per_day > 0`, `1 <= seating_capacity <= 15`; indexes on `(category, availability_status)`, `(brand, model)`, `(price_per_day)`.

### 3. `web_hubs` (`apps.hubs.models.Hub`)
Stores physical pickup and drop-off rental hubs with operating hours.
- **Fields**: `id`, `name`, `address`, `city`, `state`, `postal_code`, `contact_number`, `opening_time`, `closing_time`, `is_active`, `created_at`, `updated_at`.
- **Constraints & Indexes**: Unique `(name, city)`, check constraint `closing_time > opening_time`; index on `(city, is_active)`.

### 4. `web_bookings` (`apps.bookings.models.Booking`)
Manages customer reservations linking user, vehicle, pickup hub, and drop-off hub.
- **Fields**: `id`, `user` (FK → `users`), `car` (FK → `web_cars`), `pickup_hub` (FK → `web_hubs`), `dropoff_hub` (FK → `web_hubs`), `pickup_datetime`, `return_datetime`, `total_amount` (`DecimalField(12, 2)`), `booking_status`, `payment_status`, `created_at`, `updated_at`.
- **Constraints & Indexes**: `return_datetime > pickup_datetime`, `total_amount >= 0`; composite indexes for user status, car date windows, pickup hub schedule, and drop-off hub schedule.

### 5. `web_handovers` (`apps.handovers.models.Handover`)
Records staff-performed vehicle pickup and return inspections.
- **Fields**: `id`, `booking` (FK → `web_bookings`), `staff` (FK → `users`), `handover_type` (`pickup` | `return`), `vehicle_condition`, `fuel_level` (`0-100`), `odometer_reading`, `notes`, `handover_datetime`, `created_at`.
- **Constraints & Indexes**: Unique `(booking, handover_type)` (one pickup and one return record per booking), `0 <= fuel_level <= 100`, application-level validation requiring `staff.role` in `{staff, admin}`.

---

## Model Relationships

```mermaid
erDiagram
    USERS ||--o{ WEB_BOOKINGS : "places (user)"
    WEB_CARS ||--o{ WEB_BOOKINGS : "reserved in (car)"
    WEB_HUBS ||--o{ WEB_BOOKINGS : "pickup location (pickup_hub)"
    WEB_HUBS ||--o{ WEB_BOOKINGS : "drop-off location (dropoff_hub)"
    WEB_BOOKINGS ||--o{ WEB_HANDOVERS : "tracked by (booking)"
    USERS ||--o{ WEB_HANDOVERS : "performed by (staff)"
```

- **One `User` → Many `Booking`s** (`user.bookings`)
- **One `Car` → Many `Booking`s** (`car.bookings`)
- **One `Hub` → Many Pickup `Booking`s** (`hub.pickup_bookings`)
- **One `Hub` → Many Drop-Off `Booking`s** (`hub.dropoff_bookings`)
- **One `Booking` → Many `Handover`s** (`booking.handovers` — pickup and return records)
- **One Staff `User` → Many `Handover`s** (`staff_user.performed_handovers`)

All foreign keys use `on_delete=models.PROTECT` so active historical booking or handover records cannot be silently orphaned.

---

## Installation & Local Setup

### 1. Clone the Repository
```bash
git clone <your-github-repository-url>
cd LongDriveGo
git checkout web/core-setup
```

### 2. Python Virtual Environment Setup
```bash
python -m venv .venv
```
Activate the virtual environment:
- **Windows (PowerShell)**:
  ```powershell
  .\.venv\Scripts\Activate.ps1
  ```
- **macOS / Linux**:
  ```bash
  source .venv/bin/activate
  ```

Install Python dependencies:
```bash
python -m pip install -r requirements.txt
```

### 3. PostgreSQL Database Setup
Ensure PostgreSQL (15+ recommended) is installed and running on `127.0.0.1:5432`, then create the project role and database:

```sql
CREATE USER longdrivego_user WITH PASSWORD 'your_secure_password';
ALTER USER longdrivego_user CREATEDB;
CREATE DATABASE longdrivego OWNER longdrivego_user;
```
> Note: Granting `CREATEDB` to the local development user allows Django's test runner (`python manage.py test`) to create and tear down temporary PostgreSQL test databases.

### 4. Environment Variables
Copy `.env.example` to `.env` and fill in your local values:
```bash
cp .env.example .env
```
Required variables in `.env`:
- `DJANGO_SECRET_KEY` — Secret key for cryptographic signing
- `DJANGO_DEBUG` — `True` for local development, `False` in production
- `DJANGO_ALLOWED_HOSTS` — Comma-separated hostnames (e.g. `127.0.0.1,localhost`)
- `DJANGO_CSRF_TRUSTED_ORIGINS` — Trusted origins for CSRF protection
- `DJANGO_TIME_ZONE` — Timezone identifier (default `Asia/Kolkata`)
- `DJANGO_ADMIN_URL` — Configurable admin path (default `admin/`; customize in production)
- `API_THROTTLE_ANON`, `API_THROTTLE_USER` — DRF rate-limiting ceilings (`60/min`, `180/min`)
- `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_CONN_MAX_AGE`

---

## Security Architecture (OWASP Hardening)

| Threat Vector | Active Defense in LongDriveGo |
| --- | --- |
| **XSS & Script Injection** | Strict `Content-Security-Policy` via `config.security.SecurityHeadersMiddleware` + Django template auto-escaping |
| **Clickjacking** | `X-Frame-Options: DENY` and CSP `frame-ancestors 'none'` |
| **SQL Injection** | Parameterized Django ORM queries everywhere (zero raw SQL) |
| **CSRF** | Django `CsrfViewMiddleware` + `CSRF_COOKIE_HTTPONLY = True` + `SameSite=Lax` |
| **Credential Cracking** | Memory-hard `ScryptPasswordHasher` + 10-character minimum complexity validators |
| **Session Hijacking** | `SESSION_COOKIE_HTTPONLY = True`, `SameSite=Lax`, 1-hour expiry, browser-close invalidation, `Secure` flag in prod |
| **API Abuse / Brute-Force** | DRF `AnonRateThrottle` (`60/min`) and `UserRateThrottle` (`180/min`) |
| **Payload Exhaustion / DoS** | 5 MB request and file-upload caps (`DATA_UPLOAD_MAX_MEMORY_SIZE`, `FILE_UPLOAD_MAX_MEMORY_SIZE`) |
| **Transport Downgrade** | Automatic `SECURE_SSL_REDIRECT` and 1-year `HSTS` with preload when `DJANGO_DEBUG=False` |
| **MIME Sniffing & Browser APIs** | `X-Content-Type-Options: nosniff`, `Cross-Origin-Resource-Policy: same-origin`, restrictive `Permissions-Policy` |

### 5. Run Database Migrations
```bash
python manage.py migrate
```
Optionally create a Django superuser for `/admin/`:
```bash
python manage.py createsuperuser
```

### 6. Tailwind CSS Setup
Install Node dev dependencies and compile Tailwind CSS:
```bash
npm install
npm run build:css
```
For active frontend development with automatic rebuilds:
```bash
npm run watch:css
```

### 7. Start the Development Server
```bash
python manage.py runserver
```
Open:
- **Homepage**: http://127.0.0.1:8000/
- **API Health Check**: http://127.0.0.1:8000/api/health/
- **Django Admin**: http://127.0.0.1:8000/admin/

---

## API Documentation

### Health Check
- **Endpoint**: `GET /api/health` (also available at `GET /api/health/`)
- **Authentication**: Public (`AllowAny`)
- **Success Response (`200 OK`, `application/json`)**:
```json
{
  "status": "ok"
}
```

---

## Running Tests

Run the automated test suite against PostgreSQL:
```bash
python manage.py test api --verbosity=2
```
This validates `/api/health/`, homepage rendering, static asset references, all five PostgreSQL table names, secure password hashing, all six foreign-key relationships, and database check constraints.

---

## Git Branching Workflow

- **Feature Branch**: `web/core-setup`
- **Target Integration Branch**: `develop`
- **Initial Commit Message**: `feat: project scaffold and DB models`

To push and open a pull request targeting `develop`:
```bash
git remote add origin <your-github-repository-url>
git push -u origin web/core-setup
```
Then open a Pull Request on GitHub from `web/core-setup` into `develop`.
