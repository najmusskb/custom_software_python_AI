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
    currency_symbol = models.CharField(max_length=10, blank=True, default="�3")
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
