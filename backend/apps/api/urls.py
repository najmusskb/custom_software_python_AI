from django.urls import path

from .views import (
    BranchDetailView,
    BranchListCreateView,
    CompanyProfileView,
    UserAccountDetailView,
    UserAccountListCreateView,
    dashboard_info,
    health_check,
)

urlpatterns = [
    path("health/", health_check, name="api-health"),
    path("dashboard/", dashboard_info, name="api-dashboard"),
    path("company-profile/", CompanyProfileView.as_view(), name="api-company-profile"),
    path("branches/", BranchListCreateView.as_view(), name="api-branches"),
    path("branches/<int:pk>/", BranchDetailView.as_view(), name="api-branch-detail"),
    path("users/", UserAccountListCreateView.as_view(), name="api-users"),
    path("users/<int:pk>/", UserAccountDetailView.as_view(), name="api-user-detail"),
]
