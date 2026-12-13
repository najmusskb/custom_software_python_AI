from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import CompanyProfile
from .serializers import CompanyProfileSerializer


@api_view(["GET"])
def health_check(request):
    """Basic health check endpoint for verifying backend connectivity."""
    return Response({"status": "ok", "service": "django-backend"})


@api_view(["GET"])
def dashboard_info(request):
    """Return workspace, branch, and user metadata for the POS dashboard."""
    profile = CompanyProfile.objects.first()
    company_name = (profile.company_name if profile else "") or "Sakib Retail Ltd."
    brand_title = (profile.brand_name if profile else "") or company_name
    return Response(
        {
            "company_name": company_name,
            "branch_name": "Main Branch",
            "brand_title": brand_title,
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


def _get_profile():
    profile = CompanyProfile.objects.first()
    if profile is None:
        profile = CompanyProfile.objects.create(company_name="Sakib Retail Ltd.")
    return profile


class CompanyProfileView(APIView):
    """Read and update the single company profile record."""

    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get(self, request):
        profile = _get_profile()
        serializer = CompanyProfileSerializer(
            profile, context={"request": request}
        )
        return Response(serializer.data)

    def put(self, request):
        return self._save(request, partial=False)

    def patch(self, request):
        return self._save(request, partial=True)

    def _save(self, request, partial):
        profile = _get_profile()
        serializer = CompanyProfileSerializer(
            profile,
            data=request.data,
            partial=partial,
            context={"request": request},
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
