from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Branch, CompanyProfile, UserAccount
from .serializers import BranchSerializer, CompanyProfileSerializer, UserAccountSerializer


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
    branch = Branch.objects.filter(is_active=True).order_by("-id").first()
    return Response(
        {
            "company_name": company_name,
            "branch_name": (branch.branch_name if branch else "Main Branch"),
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


class BranchListCreateView(APIView):
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get(self, request):
        qs = Branch.objects.select_related("company").all()
        serializer = BranchSerializer(qs, many=True, context={"request": request})
        return Response(serializer.data)

    def post(self, request):
        serializer = BranchSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class BranchDetailView(APIView):
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_object(self, pk):
        try:
            return Branch.objects.get(pk=pk)
        except Branch.DoesNotExist:
            return None

    def get(self, request, pk):
        branch = self.get_object(pk)
        if not branch:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(BranchSerializer(branch, context={"request": request}).data)

    def put(self, request, pk):
        return self._save(request, pk, partial=False)

    def patch(self, request, pk):
        return self._save(request, pk, partial=True)

    def _save(self, request, pk, partial):
        branch = self.get_object(pk)
        if not branch:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = BranchSerializer(branch, data=request.data, partial=partial, context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        branch = self.get_object(pk)
        if not branch:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        branch.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class UserAccountListCreateView(APIView):
    def get(self, request):
        qs = UserAccount.objects.select_related("branch").all()
        return Response(UserAccountSerializer(qs, many=True).data)

    def post(self, request):
        serializer = UserAccountSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class UserAccountDetailView(APIView):
    def get_object(self, pk):
        try:
            return UserAccount.objects.get(pk=pk)
        except UserAccount.DoesNotExist:
            return None

    def get(self, request, pk):
        obj = self.get_object(pk)
        if not obj:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(UserAccountSerializer(obj).data)

    def put(self, request, pk):
        return self._save(request, pk, partial=False)

    def patch(self, request, pk):
        return self._save(request, pk, partial=True)

    def _save(self, request, pk, partial):
        obj = self.get_object(pk)
        if not obj:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = UserAccountSerializer(obj, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        obj = self.get_object(pk)
        if not obj:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
