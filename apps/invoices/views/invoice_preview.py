from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth.mixins import UserPassesTestMixin
from django.contrib.auth.models import AbstractUser
from django.views.generic import TemplateView


class MockAddress:
    def __init__(self, street_address, postal_code, city, state_or_province, country):
        self.street_address = street_address
        self.postal_code = postal_code
        self.city = city
        self.state_or_province = state_or_province
        self.country = country


class MockBank:
    def __init__(self, name, country, swift_code):
        self.name = name
        self.country = country
        self.swift_code = swift_code


class MockBankAccount:
    def __init__(self, bank, account_number):
        self.bank = bank
        self.account_number = account_number


class MockBusiness:
    def __init__(self, name, personal_name, address, bank_account):
        self.name = name
        self.personal_name = personal_name
        self.address = address
        self.bank_account = bank_account


class MockCustomer:
    def __init__(self, business_name, name, address):
        self.business_name = business_name
        self.name = name
        self.address = address


class MockInvoiceItem:
    def __init__(self, description, quantity, unit_price):
        self.description = description
        self.quantity = quantity
        self.unit_price = unit_price

    @property
    def amount(self):
        return self.quantity * self.unit_price


class MockInvoice:
    def __init__(self, number, date, due_date, seller, customer, items, total_amount_due):
        self.number = number
        self.date = date
        self.due_date = due_date
        self.seller = seller
        self.customer = customer
        self.items = MockItems(items)
        self.total_amount_due = total_amount_due

    @property
    def invoice_number_display(self):
        return f"{self.number:04d}"


class MockItems:
    def __init__(self, items):
        self._items = items

    def all(self):
        return self._items


class InvoicePreviewView(UserPassesTestMixin, TemplateView):
    template_name = "invoices/pdfs/invoice.html"

    def test_func(self):
        user = self.request.user
        return isinstance(user, AbstractUser) and user.is_superuser

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        seller_address = MockAddress(
            street_address="123 Rizal Street, Barangay San Isidro",
            postal_code="1100",
            city="Quezon City",
            state_or_province="Metro Manila",
            country="Philippines",
        )

        customer_address = MockAddress(
            street_address="1 Example Road",
            postal_code="10001",
            city="New York",
            state_or_province="NY",
            country="United States",
        )

        bank = MockBank(name="Sample Bank", country="Philippines", swift_code="SMPLPHMM")
        bank_account = MockBankAccount(bank=bank, account_number="0000000000")

        business = MockBusiness(
            name="Juan Dela Cruz",
            personal_name="Juan Dela Cruz",
            address=seller_address,
            bank_account=bank_account,
        )

        client = MockCustomer(business_name="Example Client Inc.", name="Jane Doe", address=customer_address)

        items = [
            MockInvoiceItem(
                description="Web development services (October 1–15) — 80 hours at $10.00/hour",
                quantity=1,
                unit_price=Decimal("46000.00"),
            ),
            MockInvoiceItem(description="Additional consulting services", quantity=2, unit_price=Decimal("5000.00")),
        ]

        total_amount = sum(item.amount for item in items)

        invoice = MockInvoice(
            number=1,
            date=date.today(),
            due_date=date.today() + timedelta(days=30),
            seller=business,
            customer=client,
            items=items,
            total_amount_due=total_amount,
        )

        context.update({"invoice": invoice, "business": business, "client": client})
        return context
