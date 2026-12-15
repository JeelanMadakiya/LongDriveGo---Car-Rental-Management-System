"""Root URL configuration for LongDriveGo."""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from . import views

urlpatterns = [
    path(settings.ADMIN_URL, admin.site.urls),
    # REST API
    path("api/", include("api.urls")),
    # Public Website Routes
    path("", views.home_view, name="home"),
    path("cars/", views.section_placeholder_view, {"section_key": "cars"}, name="explore-cars"),
    path("hubs/", views.section_placeholder_view, {"section_key": "hubs"}, name="rental-hubs"),
    path("about/", views.section_placeholder_view, {"section_key": "about"}, name="about"),
    path("contact/", views.section_placeholder_view, {"section_key": "contact"}, name="contact"),
    path("sign-in/", views.section_placeholder_view, {"section_key": "signin"}, name="sign-in"),
    path("register/", views.section_placeholder_view, {"section_key": "register"}, name="register"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
