from django.contrib import admin

from .models import CompanyProfile


@admin.register(CompanyProfile)
class CompanyProfileAdmin(admin.ModelAdmin):
    list_display = ("company_name", "company_type", "phone", "email", "is_active", "updated_at")
    search_fields = ("company_name", "legal_name", "email", "phone", "tin_number")
