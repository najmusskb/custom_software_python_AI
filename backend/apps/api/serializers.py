from django.contrib.auth.hashers import make_password
from rest_framework import serializers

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


class CompanyProfileSerializer(serializers.ModelSerializer):
    logo_url = serializers.SerializerMethodField()

    class Meta:
        model = CompanyProfile
        fields = "__all__"

    def get_logo_url(self, obj):
        if not obj.logo:
            return None
        request = self.context.get("request")
        url = obj.logo.url
        return request.build_absolute_uri(url) if request else url


class BranchSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(source="company.company_name", read_only=True)
    logo_url = serializers.SerializerMethodField()

    class Meta:
        model = Branch
        fields = "__all__"

    def get_logo_url(self, obj):
        if not obj.logo:
            return None
        request = self.context.get("request")
        url = obj.logo.url
        return request.build_absolute_uri(url) if request else url


class UserAccountSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source="branch.branch_name", read_only=True)
    password = serializers.CharField(write_only=True, required=False, allow_blank=True)

    class Meta:
        model = UserAccount
        fields = "__all__"

    def validate(self, attrs):
        if self.instance is None and not attrs.get("password"):
            raise serializers.ValidationError({"password": "Password is required."})
        return attrs

    def create(self, validated_data):
        password = validated_data.pop("password", "")
        user = UserAccount(**validated_data)
        user.password = make_password(password)
        user.save()
        return user

    def update(self, instance, validated_data):
        password = validated_data.pop("password", None)
        for key, value in validated_data.items():
            setattr(instance, key, value)
        if password:
            instance.password = make_password(password)
        instance.save()
        return instance


class BranchScopedNameSerializerMixin:
    name_field = ""

    def validate(self, attrs):
        branch = attrs.get("branch")
        if branch is None and self.instance is not None:
            branch = self.instance.branch
        name = attrs.get(self.name_field)
        if name is None and self.instance is not None:
            name = getattr(self.instance, self.name_field)
        if branch and name:
            qs = self.Meta.model.objects.filter(
                branch=branch, **{f"{self.name_field}__iexact": name}
            )
            if self.instance is not None:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError(
                    {self.name_field: "This name already exists in this branch."}
                )
        return attrs


class CategorySerializer(BranchScopedNameSerializerMixin, serializers.ModelSerializer):
    branch_name = serializers.CharField(source="branch.branch_name", read_only=True)

    class Meta:
        model = Category
        fields = [
            "id",
            "branch",
            "branch_name",
            "category_name",
            "is_active",
            "created_at",
            "updated_at",
        ]

    name_field = "category_name"


class UnitSerializer(BranchScopedNameSerializerMixin, serializers.ModelSerializer):
    branch_name = serializers.CharField(source="branch.branch_name", read_only=True)

    class Meta:
        model = Unit
        fields = [
            "id",
            "branch",
            "branch_name",
            "unit_name",
            "is_active",
            "created_at",
            "updated_at",
        ]

    name_field = "unit_name"


class AreaSerializer(BranchScopedNameSerializerMixin, serializers.ModelSerializer):
    branch_name = serializers.CharField(source="branch.branch_name", read_only=True)

    class Meta:
        model = Area
        fields = [
            "id",
            "branch",
            "branch_name",
            "area_name",
            "is_active",
            "created_at",
            "updated_at",
        ]

    name_field = "area_name"


class ProductSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source="branch.branch_name", read_only=True)
    category_name = serializers.CharField(source="category.category_name", read_only=True)
    unit_name = serializers.CharField(source="unit.unit_name", read_only=True)
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            "id",
            "branch",
            "branch_name",
            "product_code",
            "category",
            "category_name",
            "product_name",
            "unit",
            "unit_name",
            "vat_percent",
            "reorder_level",
            "purchase_rate",
            "sale_rate",
            "wholesale_rate",
            "is_service",
            "is_serial",
            "is_active",
            "image",
            "image_url",
            "created_at",
            "updated_at",
        ]

    def get_image_url(self, obj):
        if not obj.image:
            return None
        request = self.context.get("request")
        url = obj.image.url
        return request.build_absolute_uri(url) if request else url

    def validate(self, attrs):
        instance = self.instance
        branch = attrs.get("branch") or (instance.branch if instance else None)
        category = attrs.get("category") or (instance.category if instance else None)
        unit = attrs.get("unit") or (instance.unit if instance else None)

        if category and branch and category.branch_id != branch.id:
            raise serializers.ValidationError(
                {"category": "Selected category does not belong to this branch."}
            )
        if unit and branch and unit.branch_id != branch.id:
            raise serializers.ValidationError(
                {"unit": "Selected unit does not belong to this branch."}
            )

        code = attrs.get("product_code")
        if code is not None:
            code = str(code).strip().upper()
            attrs["product_code"] = code
            if branch and code:
                qs = Product.objects.filter(branch=branch, product_code__iexact=code)
                if instance is not None:
                    qs = qs.exclude(pk=instance.pk)
                if qs.exists():
                    raise serializers.ValidationError(
                        {"product_code": "This product code already exists in this branch."}
                    )

        name = attrs.get("product_name")
        if name is not None:
            attrs["product_name"] = str(name).strip()

        return attrs

    @staticmethod
    def _code_number(code):
        digits = "".join(ch for ch in (code or "") if ch.isdigit())
        return int(digits) if digits.isdigit() else 0

    def create(self, validated_data):
        validated_data["code_number"] = self._code_number(
            validated_data.get("product_code")
        )
        return super().create(validated_data)

    def update(self, instance, validated_data):
        if "product_code" in validated_data:
            validated_data["code_number"] = self._code_number(
                validated_data["product_code"]
            )
        return super().update(instance, validated_data)


class PartySerializerMixin:
    code_field = ""
    name_field = ""

    def validate(self, attrs):
        instance = self.instance
        branch = attrs.get("branch")
        if branch is None and instance is not None:
            branch = instance.branch
        area = attrs.get("area")
        if area is not None and branch is not None and area.branch_id != branch.id:
            raise serializers.ValidationError(
                {"area": "Selected area does not belong to this branch."}
            )
        for field_name in (self.code_field, self.name_field):
            value = attrs.get(field_name)
            if value is None and instance is not None:
                value = getattr(instance, field_name)
            if branch is not None and value:
                qs = self.Meta.model.objects.filter(
                    branch=branch, **{f"{field_name}__iexact": value}
                )
                if instance is not None:
                    qs = qs.exclude(pk=instance.pk)
                if qs.exists():
                    raise serializers.ValidationError(
                        {field_name: "This value already exists in this branch."}
                    )
        return attrs


class SupplierSerializer(PartySerializerMixin, serializers.ModelSerializer):
    branch_name = serializers.CharField(source="branch.branch_name", read_only=True)
    area_name = serializers.CharField(source="area.area_name", read_only=True)

    class Meta:
        model = Supplier
        fields = [
            "id",
            "branch",
            "branch_name",
            "supplier_code",
            "supplier_name",
            "owner_name",
            "address",
            "area",
            "area_name",
            "phone",
            "mobile",
            "contact_person",
            "email",
            "previous_due",
            "is_active",
            "created_at",
            "updated_at",
        ]

    code_field = "supplier_code"
    name_field = "supplier_name"


class CustomerSerializer(PartySerializerMixin, serializers.ModelSerializer):
    branch_name = serializers.CharField(source="branch.branch_name", read_only=True)
    area_name = serializers.CharField(source="area.area_name", read_only=True)

    class Meta:
        model = Customer
        fields = [
            "id",
            "branch",
            "branch_name",
            "customer_code",
            "customer_name",
            "owner_name",
            "address",
            "area",
            "area_name",
            "phone",
            "mobile",
            "contact_person",
            "email",
            "previous_due",
            "is_active",
            "created_at",
            "updated_at",
        ]

    code_field = "customer_code"
    name_field = "customer_name"
