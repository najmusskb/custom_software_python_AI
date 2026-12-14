from django.contrib import admin

from .models import Branch, CompanyProfile


@admin.register(CompanyProfile)
class CompanyProfileAdmin(admin.ModelAdmin):
    list_display = ("company_name", "company_type", "phone", "email", "is_active", "updated_at")
    search_fields = ("company_name", "legal_name", "email", "phone", "tin_number")


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ("branch_name", "branch_code", "branch_type", "city", "phone", "is_active", "updated_at")
    list_filter = ("branch_type", "is_active", "city")
    search_fields = ("branch_name", "branch_code", "phone", "mobile", "email", "city")
