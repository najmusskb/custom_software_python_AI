from django.db import models


class CompanyProfile(models.Model):
    """Single-record store for the business identity used across the ERP."""

    COMPANY_TYPE_CHOICES = [
        ("sole", "Sole Proprietorship"),
        ("partnership", "Partnership"),
        ("llc", "Limited Liability Company (LLC)"),
        ("private", "Private Limited Company"),
        ("public", "Public Limited Company"),
        ("coop", "Co-operative"),
        ("other", "Other"),
    ]

    # Identity
    company_name = models.CharField(max_length=200)
    legal_name = models.CharField(max_length=200, blank=True)
    brand_name = models.CharField(max_length=200, blank=True)
    company_type = models.CharField(
        max_length=20, choices=COMPANY_TYPE_CHOICES, default="sole"
    )
    industry = models.CharField(max_length=150, blank=True)
    tagline = models.CharField(max_length=255, blank=True)
    about = models.TextField(blank=True)
    logo = models.ImageField(upload_to="company/", blank=True, null=True)

    # Legal & tax
    incorporation_date = models.DateField(blank=True, null=True)
    trade_license_no = models.CharField(max_length=100, blank=True)
    trade_license_expiry = models.DateField(blank=True, null=True)
    registration_no = models.CharField(
        max_length=100, blank=True, help_text="RJSC / company registration number"
    )
    tin_number = models.CharField(max_length=100, blank=True)
    bin_number = models.CharField(max_length=100, blank=True)
    vat_registration_no = models.CharField(max_length=100, blank=True)
    tax_office = models.CharField(max_length=150, blank=True)

    # Contact
    phone = models.CharField(max_length=50, blank=True)
    mobile = models.CharField(max_length=50, blank=True)
    alt_phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    support_email = models.EmailField(blank=True)
    website = models.URLField(blank=True)

    # Address
    address_line1 = models.CharField(max_length=255, blank=True)
    address_line2 = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100, blank=True)
    area = models.CharField(max_length=100, blank=True)
    district = models.CharField(max_length=100, blank=True)
    postal_code = models.CharField(max_length=20, blank=True)
    country = models.CharField(max_length=100, blank=True, default="Bangladesh")
    google_map_url = models.URLField(blank=True)

    # Finance & banking
    currency_code = models.CharField(max_length=10, blank=True, default="BDT")
    currency_symbol = models.CharField(max_length=10, blank=True, default="৳")
    fiscal_year_start = models.CharField(
        max_length=5, blank=True, default="07-01", help_text="Format MM-DD"
    )
    default_tax_rate = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    bank_name = models.CharField(max_length=150, blank=True)
    bank_account_name = models.CharField(max_length=150, blank=True)
    bank_account_no = models.CharField(max_length=100, blank=True)
    bank_branch = models.CharField(max_length=150, blank=True)
    bank_routing_no = models.CharField(max_length=50, blank=True)
    bank_swift = models.CharField(max_length=50, blank=True)

    # Invoice defaults
    invoice_prefix = models.CharField(max_length=30, blank=True, default="INV")
    invoice_footer = models.CharField(max_length=255, blank=True)
    terms_and_conditions = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Company Profile"
        verbose_name_plural = "Company Profile"

    def __str__(self):
        return self.company_name or f"Company #{self.pk}"


class Branch(models.Model):
    BRANCH_TYPE_CHOICES = [
        ("main", "Main Branch"),
        ("sub", "Sub Branch"),
        ("warehouse", "Warehouse"),
        ("showroom", "Showroom"),
        ("other", "Other"),
    ]

    branch_name = models.CharField(max_length=150)
    branch_code = models.CharField(max_length=30, unique=True)
    branch_type = models.CharField(max_length=20, choices=BRANCH_TYPE_CHOICES, default="main")
    company = models.ForeignKey(
        CompanyProfile, on_delete=models.SET_NULL, null=True, blank=True, related_name="branches"
    )
    logo = models.ImageField(upload_to="branches/", blank=True, null=True)
    manager_name = models.CharField(max_length=120, blank=True)
    phone = models.CharField(max_length=50, blank=True)
    mobile = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    address_line1 = models.CharField(max_length=255, blank=True)
    address_line2 = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100, blank=True)
    area = models.CharField(max_length=100, blank=True)
    district = models.CharField(max_length=100, blank=True)
    postal_code = models.CharField(max_length=20, blank=True)
    country = models.CharField(max_length=100, blank=True, default="Bangladesh")
    opening_date = models.DateField(blank=True, null=True)
    trade_license_no = models.CharField(max_length=100, blank=True)
    bin_number = models.CharField(max_length=100, blank=True)
    note = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "tbl_branch"
        ordering = ["-is_active", "branch_name"]
        verbose_name = "Branch"
        verbose_name_plural = "Branches"

    def __str__(self):
        return f"{self.branch_name} ({self.branch_code})"


class UserAccount(models.Model):
    USER_TYPE_CHOICES = [
        ("super_admin", "Super Admin"),
        ("admin", "Admin"),
        ("entry_user", "Entry User"),
        ("user", "User"),
    ]

    full_name = models.CharField(max_length=150)
    username = models.CharField(max_length=60, unique=True)
    password = models.CharField(max_length=128)
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default="user")
    branch = models.ForeignKey(
        Branch, on_delete=models.SET_NULL, null=True, blank=True, related_name="users"
    )
    email = models.EmailField(blank=True)
    mobile = models.CharField(max_length=50, blank=True)
    designation = models.CharField(max_length=100, blank=True)
    access_permissions = models.JSONField(default=dict, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "tbl_user"
        ordering = ["-is_active", "username"]
        verbose_name = "User Account"
        verbose_name_plural = "User Accounts"

    def __str__(self):
        return f"{self.username} ({self.user_type})"


class BranchScopedNameItem(models.Model):
    branch = models.ForeignKey(
        Branch, on_delete=models.CASCADE, related_name="%(class)s_items"
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Category(BranchScopedNameItem):
    category_name = models.CharField(max_length=120)

    class Meta:
        db_table = "tbl_category"
        ordering = ["category_name"]
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        constraints = [
            models.UniqueConstraint(
                fields=["branch", "category_name"], name="uniq_category_branch_name"
            )
        ]

    def __str__(self):
        return self.category_name


class Unit(BranchScopedNameItem):
    unit_name = models.CharField(max_length=120)

    class Meta:
        db_table = "tbl_unit"
        ordering = ["unit_name"]
        verbose_name = "Unit"
        verbose_name_plural = "Units"
        constraints = [
            models.UniqueConstraint(
                fields=["branch", "unit_name"], name="uniq_unit_branch_name"
            )
        ]

    def __str__(self):
        return self.unit_name


class Area(BranchScopedNameItem):
    area_name = models.CharField(max_length=120)

    class Meta:
        db_table = "tbl_area"
        ordering = ["area_name"]
        verbose_name = "Area"
        verbose_name_plural = "Areas"
        constraints = [
            models.UniqueConstraint(
                fields=["branch", "area_name"], name="uniq_area_branch_name"
            )
        ]

    def __str__(self):
        return self.area_name


class Product(BranchScopedNameItem):
    branch = models.ForeignKey(
        Branch, on_delete=models.CASCADE, related_name="products"
    )
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="products"
    )
    unit = models.ForeignKey(
        Unit, on_delete=models.PROTECT, related_name="products"
    )
    product_code = models.CharField(max_length=30)
    code_number = models.PositiveBigIntegerField(default=0, editable=False)
    product_name = models.CharField(max_length=200)
    vat_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    reorder_level = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    purchase_rate = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    sale_rate = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    wholesale_rate = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    is_service = models.BooleanField(default=False)
    is_serial = models.BooleanField(default=False)

    class Meta:
        db_table = "tbl_product"
        ordering = ["product_name"]
        verbose_name = "Product"
        verbose_name_plural = "Products"
        constraints = [
            models.UniqueConstraint(
                fields=["branch", "product_code"], name="uniq_product_branch_code"
            )
        ]
        indexes = [
            models.Index(fields=["branch", "is_active"], name="idx_product_branch_active"),
            models.Index(fields=["branch", "category"], name="idx_product_branch_category"),
            models.Index(fields=["branch", "product_name"], name="idx_product_branch_name"),
            models.Index(fields=["branch", "code_number"], name="idx_product_branch_code_number"),
            models.Index(fields=["branch", "-created_at"], name="idx_product_branch_created"),
        ]

    def __str__(self):
        return f"{self.product_code} - {self.product_name}"


class Party(BranchScopedNameItem):
    area = models.ForeignKey(
        Area,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="%(class)s_parties",
    )
    owner_name = models.CharField(max_length=150, blank=True)
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    mobile = models.CharField(max_length=50, blank=True)
    contact_person = models.CharField(max_length=150, blank=True)
    email = models.EmailField(blank=True)
    previous_due = models.DecimalField(max_digits=14, decimal_places=2, default=0)

    class Meta:
        abstract = True


class Supplier(Party):
    supplier_code = models.CharField(max_length=30)
    supplier_name = models.CharField(max_length=150)

    class Meta:
        db_table = "tbl_supplier"
        ordering = ["supplier_name"]
        verbose_name = "Supplier"
        verbose_name_plural = "Suppliers"
        constraints = [
            models.UniqueConstraint(
                fields=["branch", "supplier_code"], name="uniq_supplier_branch_code"
            ),
            models.UniqueConstraint(
                fields=["branch", "supplier_name"], name="uniq_supplier_branch_name"
            ),
        ]

    def __str__(self):
        return f"{self.supplier_code} - {self.supplier_name}"


class Customer(Party):
    customer_code = models.CharField(max_length=30)
    customer_name = models.CharField(max_length=150)

    class Meta:
        db_table = "tbl_customer"
        ordering = ["customer_name"]
        verbose_name = "Customer"
        verbose_name_plural = "Customers"
        constraints = [
            models.UniqueConstraint(
                fields=["branch", "customer_code"], name="uniq_customer_branch_code"
            ),
            models.UniqueConstraint(
                fields=["branch", "customer_name"], name="uniq_customer_branch_name"
            ),
        ]

    def __str__(self):
        return f"{self.customer_code} - {self.customer_name}"
