from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["GET"])
def health_check(request):
    """Basic health check endpoint for verifying backend connectivity."""
    return Response({"status": "ok", "service": "django-backend"})


@api_view(["GET"])
def dashboard_info(request):
    """Return workspace, branch, and user metadata for the POS dashboard."""
    return Response(
        {
            "company_name": "Sakib Retail Ltd.",
            "branch_name": "Main Branch",
            "brand_title": "SakibPos SaaS",
            "user": {
                "name": "Sakib",
                "display_name": "Sakib",
            },
            "subscription": {
                "plan": "Pro",
                "status": "active",
            },
        }
    )
