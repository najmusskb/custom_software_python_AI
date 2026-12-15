from django.test import TestCase
from django.urls import reverse

from .models import Branch, Category, Product, Unit


class HealthCheckTests(TestCase):
    def test_health_endpoint_returns_ok(self):
        response = self.client.get(reverse("api-health"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {"status": "ok", "service": "django-backend"},
        )

    def test_dashboard_endpoint_returns_metadata(self):
        response = self.client.get(reverse("api-dashboard"))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["company_name"], "Sakib Retail Ltd.")
        self.assertEqual(data["branch_name"], "Main Branch")


class ProductApiTests(TestCase):
    def setUp(self):
        self.branch = Branch.objects.create(
            branch_name="Main Branch", branch_code="MAIN"
        )
        self.category = Category.objects.create(
            branch=self.branch, category_name="General"
        )
        self.unit = Unit.objects.create(branch=self.branch, unit_name="Pcs")

    def product_payload(self, code="P0001", name="Test Product"):
        return {
            "branch": self.branch.id,
            "product_code": code,
            "category": self.category.id,
            "product_name": name,
            "unit": self.unit.id,
            "vat_percent": "0",
            "reorder_level": "0",
            "purchase_rate": "10.00",
            "sale_rate": "15.00",
            "wholesale_rate": "12.00",
            "is_service": "false",
            "is_serial": "false",
            "is_active": "true",
        }

    def test_next_product_code_starts_at_p0001(self):
        response = self.client.get(
            reverse("api-product-next-code"), {"branch": self.branch.id}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["code"], "P0001")

    def test_product_create_and_next_code_increment(self):
        payload = self.product_payload()
        payload["is_serial"] = "true"
        response = self.client.post(reverse("api-products"), payload)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["product_code"], "P0001")
        self.assertTrue(response.json()["is_serial"])

        response = self.client.get(
            reverse("api-product-next-code"), {"branch": self.branch.id}
        )
        self.assertEqual(response.json()["code"], "P0002")

    def test_product_list_is_paginated_and_searchable(self):
        for number in range(1, 28):
            Product.objects.create(
                branch=self.branch,
                category=self.category,
                unit=self.unit,
                product_code=f"P{number:04d}",
                code_number=number,
                product_name=f"Item {number:04d}",
            )

        response = self.client.get(
            reverse("api-products"), {"branch": self.branch.id, "page_size": 25}
        )
        data = response.json()
        self.assertEqual(data["count"], 27)
        self.assertEqual(len(data["results"]), 25)

        response = self.client.get(
            reverse("api-products"), {"branch": self.branch.id, "q": "P0002"}
        )
        data = response.json()
        self.assertEqual(data["count"], 1)
        self.assertEqual(data["results"][0]["product_code"], "P0002")
