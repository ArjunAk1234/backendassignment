from django.test import TestCase
from rest_framework.test import APIClient
from .models import Customer

class CreditSystemTests(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.customer = Customer.objects.create(
            first_name="John",
            last_name="Doe",
            age=30,
            phone_number="9999999999",
            monthly_income=50000,
            approved_limit=1800000
        )

    def test_register_api(self):
        response = self.client.post("/register", {
            "first_name": "Test",
            "last_name": "User",
            "age": 25,
            "phone_number": "8888888888",
            "monthly_income": 40000
        }, format="json")

        self.assertEqual(response.status_code, 200)

    def test_check_eligibility_api(self):
        response = self.client.post("/check-eligibility", {
            "customer_id": self.customer.id,
            "loan_amount": 100000,
            "interest_rate": 12,
            "tenure": 12
        }, format="json")

        self.assertEqual(response.status_code, 200)

    def test_create_loan_api(self):
        response = self.client.post("/create-loan", {
            "customer_id": self.customer.id,
            "loan_amount": 50000,
            "interest_rate": 12,
            "tenure": 12
        }, format="json")

        self.assertEqual(response.status_code, 200)