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
