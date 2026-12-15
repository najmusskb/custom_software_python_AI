from django.contrib.auth.hashers import check_password
from django.db.models import Max, Q
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.pagination import PageNumberPagination
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import (
    Area,
    Branch,
    Category,
    CompanyProfile,
    Customer,
    Product,
    Supplier,
    Unit,
    UserAccount,
)
from .serializers import (
    AreaSerializer,
    BranchSerializer,
    CategorySerializer,
    CompanyProfileSerializer,
    CustomerSerializer,
    ProductSerializer,
    SupplierSerializer,
    UnitSerializer,
    UserAccountSerializer,
)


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

    def _guard_super_admin(self, obj):
        if obj.user_type == "super_admin":
            return Response(
                {"detail": "Super admin cannot be modified or deleted."},
                status=status.HTTP_403_FORBIDDEN,
            )
        return None

    def _save(self, request, pk, partial):
        obj = self.get_object(pk)
        if not obj:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        blocked = self._guard_super_admin(obj)
        if blocked:
            return blocked
        serializer = UserAccountSerializer(obj, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        obj = self.get_object(pk)
        if not obj:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        blocked = self._guard_super_admin(obj)
        if blocked:
            return blocked
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class BranchScopedNameListCreateView(APIView):
    model = None
    serializer_class = None

    def get(self, request):
        qs = self.model.objects.select_related("branch").all()
        branch_id = request.query_params.get("branch") or request.query_params.get("branch_id")
        if branch_id:
            if str(branch_id).isdigit():
                qs = qs.filter(branch_id=branch_id)
            else:
                qs = qs.none()
        serializer = self.serializer_class(qs, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class BranchScopedNameDetailView(APIView):
    model = None
    serializer_class = None

    def get_object(self, pk):
        try:
            return self.model.objects.get(pk=pk)
        except self.model.DoesNotExist:
            return None

    def get(self, request, pk):
        obj = self.get_object(pk)
        if not obj:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(self.serializer_class(obj).data)

    def put(self, request, pk):
        return self._save(request, pk, partial=False)

    def patch(self, request, pk):
        return self._save(request, pk, partial=True)

    def _save(self, request, pk, partial):
        obj = self.get_object(pk)
        if not obj:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.serializer_class(obj, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        obj = self.get_object(pk)
        if not obj:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class CategoryListCreateView(BranchScopedNameListCreateView):
    model = Category
    serializer_class = CategorySerializer


class CategoryDetailView(BranchScopedNameDetailView):
    model = Category
    serializer_class = CategorySerializer


class UnitListCreateView(BranchScopedNameListCreateView):
    model = Unit
    serializer_class = UnitSerializer


class UnitDetailView(BranchScopedNameDetailView):
    model = Unit
    serializer_class = UnitSerializer


class AreaListCreateView(BranchScopedNameListCreateView):
    model = Area
    serializer_class = AreaSerializer


class AreaDetailView(BranchScopedNameDetailView):
    model = Area
    serializer_class = AreaSerializer


def _next_party_code(model, branch_id, code_field, prefix):
    highest = 165
    values = model.objects.filter(branch_id=branch_id).values_list(code_field, flat=True)
    for value in values:
        digits = "".join(ch for ch in (value or "") if ch.isdigit())
        if digits.isdigit():
            highest = max(highest, int(digits))
    return f"{prefix}{highest + 1:05d}"


class PartyNextCodeView(APIView):
    model = None
    code_field = ""
    prefix = ""

    def get(self, request):
        branch_id = request.query_params.get("branch") or request.query_params.get("branch_id")
        if not branch_id or not str(branch_id).isdigit():
            return Response(
                {"detail": "A valid branch is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response(
            {"code": _next_party_code(self.model, branch_id, self.code_field, self.prefix)}
        )


class PartyListCreateView(BranchScopedNameListCreateView):
    def get(self, request):
        qs = self.model.objects.select_related("branch", "area").all()
        branch_id = request.query_params.get("branch") or request.query_params.get("branch_id")
        if branch_id:
            if str(branch_id).isdigit():
                qs = qs.filter(branch_id=branch_id)
            else:
                qs = qs.none()
        serializer = self.serializer_class(qs, many=True)
        return Response(serializer.data)


class PartyDetailView(BranchScopedNameDetailView):
    pass


class SupplierListCreateView(PartyListCreateView):
    model = Supplier
    serializer_class = SupplierSerializer
    code_field = "supplier_code"
    prefix = "S"


class SupplierDetailView(PartyDetailView):
    model = Supplier
    serializer_class = SupplierSerializer


class SupplierNextCodeView(PartyNextCodeView):
    model = Supplier
    code_field = "supplier_code"
    prefix = "S"


class CustomerListCreateView(PartyListCreateView):
    model = Customer
    serializer_class = CustomerSerializer
    code_field = "customer_code"
    prefix = "C"


class CustomerDetailView(PartyDetailView):
    model = Customer
    serializer_class = CustomerSerializer


class CustomerNextCodeView(PartyNextCodeView):
    model = Customer
    code_field = "customer_code"
    prefix = "C"


PRODUCT_CODE_START = 0


class ProductPaginator(PageNumberPagination):
    page_size = 25
    page_size_query_param = "page_size"
    max_page_size = 100


def _next_product_code(branch_id):
    highest = (
        Product.objects.filter(branch_id=branch_id)
        .aggregate(Max("code_number"))["code_number__max"]
        or PRODUCT_CODE_START
    )
    return f"P{highest + 1:04d}"


class ProductNextCodeView(APIView):
    def get(self, request):
        branch_id = request.query_params.get("branch") or request.query_params.get("branch_id")
        if not branch_id or not str(branch_id).isdigit():
            return Response(
                {"detail": "A valid branch is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response({"code": _next_product_code(branch_id)})


class ProductListCreateView(APIView):
    parser_classes = [MultiPartParser, FormParser, JSONParser]
    paginator = ProductPaginator()

    def get(self, request):
        branch_id = request.query_params.get("branch") or request.query_params.get("branch_id")
        if not branch_id or not str(branch_id).isdigit():
            return Response(
                {"detail": "A valid branch is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        qs = Product.objects.select_related("branch", "category", "unit").filter(
            branch_id=branch_id
        )

        query = (
            request.query_params.get("q") or request.query_params.get("search") or ""
        ).strip()
        if query:
            qs = qs.filter(
                Q(product_code__istartswith=query) | Q(product_name__istartswith=query)
            )

        category_id = request.query_params.get("category")
        if category_id:
            if str(category_id).isdigit():
                qs = qs.filter(category_id=category_id)
            else:
                qs = qs.none()

        is_active = request.query_params.get("is_active")
        if is_active not in (None, "", "all"):
            qs = qs.filter(is_active=str(is_active).lower() in ("1", "true", "yes"))

        is_serial = request.query_params.get("is_serial")
        if is_serial not in (None, "", "all"):
            qs = qs.filter(is_serial=str(is_serial).lower() in ("1", "true", "yes"))

        ordering = request.query_params.get("ordering") or "product_name"
        ordering_map = {
            "product_name": "product_name",
            "-product_name": "-product_name",
            "product_code": "product_code",
            "-product_code": "-product_code",
            "created_at": "created_at",
            "-created_at": "-created_at",
            "sale_rate": "sale_rate",
            "-sale_rate": "-sale_rate",
        }
        qs = qs.order_by(ordering_map.get(ordering, "product_name"))

        page = self.paginator.paginate_queryset(qs, request, view=self)
        serializer = ProductSerializer(page, many=True, context={"request": request})
        return self.paginator.get_paginated_response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        if not str(data.get("product_code") or "").strip():
            branch_id = data.get("branch") or request.query_params.get("branch")
            if branch_id and str(branch_id).isdigit():
                data["product_code"] = _next_product_code(branch_id)
        serializer = ProductSerializer(data=data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class ProductDetailView(APIView):
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_object(self, pk):
        try:
            return Product.objects.select_related("branch", "category", "unit").get(pk=pk)
        except Product.DoesNotExist:
            return None

    def get(self, request, pk):
        product = self.get_object(pk)
        if not product:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(ProductSerializer(product, context={"request": request}).data)

    def put(self, request, pk):
        return self._save(request, pk, partial=False)

    def patch(self, request, pk):
        return self._save(request, pk, partial=True)

    def _save(self, request, pk, partial):
        product = self.get_object(pk)
        if not product:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductSerializer(
            product, data=request.data, partial=partial, context={"request": request}
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        product = self.get_object(pk)
        if not product:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class LoginView(APIView):
    def post(self, request):
        username = (request.data.get("username") or "").strip()
        password = request.data.get("password") or ""
        if not username or not password:
            return Response({"detail": "Username and password required."}, status=status.HTTP_400_BAD_REQUEST)
        try:
            user = UserAccount.objects.select_related("branch").get(username=username)
        except UserAccount.DoesNotExist:
            return Response({"detail": "Invalid username or password."}, status=status.HTTP_401_UNAUTHORIZED)
        if not user.is_active:
            return Response({"detail": "This user is inactive."}, status=status.HTTP_403_FORBIDDEN)
        if not (check_password(password, user.password) or user.password == password):
            return Response({"detail": "Invalid username or password."}, status=status.HTTP_401_UNAUTHORIZED)
        data = UserAccountSerializer(user).data
        data.pop("password", None)
        return Response({"user": data})
