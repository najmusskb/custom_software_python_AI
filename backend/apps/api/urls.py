from django.urls import path
from .views import dashboard_info, health_check

urlpatterns = [
    path("health/", health_check, name="api-health"),
    path("dashboard/", dashboard_info, name="api-dashboard"),
]
