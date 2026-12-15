"""URL routing for LongDriveGo REST API."""
from django.urls import path

from .views import health_check

app_name = "api"

urlpatterns = [
    path("health", health_check, name="health-check-no-slash"),
    path("health/", health_check, name="health-check"),
]
