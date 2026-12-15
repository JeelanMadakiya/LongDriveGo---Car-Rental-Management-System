"""Security middleware for LongDriveGo.

Adds defense-in-depth HTTP security headers (Content-Security-Policy,
Permissions-Policy, Cross-Origin-Resource-Policy) to mitigate XSS,
clickjacking, MIME sniffing, and data-exfiltration attacks.
"""


class SecurityHeadersMiddleware:
    """Attach hardened security headers to every HTTP response."""

    CSP_POLICY = (
        "default-src 'self'; "
        "script-src 'self'; "
        "style-src 'self' https://fonts.googleapis.com; "
        "font-src 'self' https://fonts.gstatic.com; "
        "img-src 'self' data:; "
        "connect-src 'self'; "
        "frame-ancestors 'none'; "
        "base-uri 'self'; "
        "form-action 'self'; "
        "object-src 'none'"
    )

    PERMISSIONS_POLICY = (
        "accelerometer=(), camera=(), geolocation=(), gyroscope=(), "
        "magnetometer=(), microphone=(), payment=(), usb=()"
    )

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        # Apply strict CSP to public/API responses (Django admin uses inline styles/scripts)
        if not request.path.startswith("/admin/"):
            response.setdefault("Content-Security-Policy", self.CSP_POLICY)

        response.setdefault("Permissions-Policy", self.PERMISSIONS_POLICY)
        response.setdefault("Cross-Origin-Resource-Policy", "same-origin")
        return response
