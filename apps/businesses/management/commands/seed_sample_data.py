from datetime import date
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from apps.businesses.models import Business, Customer, Income

User = get_user_model()

# Obviously fake sample income: round amounts totalling 150k / 200k / 250k / 300k per quarter in 2026
# (matches the README screenshot; Q1 stays under the ₱250,000 exemption so its tax due is ₱0, Q2-Q4 have
# tax due, and the ₱900,000 total is well under the ₱3M VAT threshold).
SAMPLE_YEAR = 2026
SAMPLE_CUSTOMER = {"business_name": "Sample Client Co.", "email": "client@example.com"}
SAMPLE_INCOMES = [
    # Q1: 150,000
    (date(2026, 2, 10), "Sample website design project", Decimal("90000")),
    (date(2026, 3, 18), "Sample consulting services", Decimal("60000")),
    # Q2: 200,000
    (date(2026, 4, 22), "Sample website maintenance", Decimal("120000")),
    (date(2026, 6, 9), "Sample branding project", Decimal("80000")),
    # Q3: 250,000
    (date(2026, 7, 15), "Sample consulting services", Decimal("150000")),
    (date(2026, 9, 3), "Sample website design project", Decimal("100000")),
    # Q4: 300,000
    (date(2026, 10, 20), "Sample branding project", Decimal("170000")),
    (date(2026, 11, 27), "Sample consulting services", Decimal("130000")),
]


class Command(BaseCommand):
    help = "Seed obviously fake sample income (150k/200k/250k/300k per quarter) for demos and screenshots."

    def add_arguments(self, parser):
        parser.add_argument("--email", default="demo@example.com", help="User to seed sample data for.")
        parser.add_argument(
            "--replace",
            action="store_true",
            help=f"Delete the user's existing {SAMPLE_YEAR} income before seeding.",
        )

    def handle(self, *args, **options):
        email = options["email"]
        user = User.objects.filter(email=email).first()
        if user is None:
            user = User.objects.create_user(email=email, password="demo1234")
            self.stdout.write(
                self.style.WARNING(f"Created demo user {email} with password 'demo1234' (local demo only).")
            )

        Business.objects.get_or_create(user=user, defaults={"name": "Demo Consulting"})
        customer, _ = Customer.objects.get_or_create(
            user=user, business_name=SAMPLE_CUSTOMER["business_name"], defaults=SAMPLE_CUSTOMER
        )

        if options["replace"]:
            deleted, _ = Income.objects.filter(user=user, date__year=SAMPLE_YEAR).delete()
            self.stdout.write(f"Removed {deleted} existing {SAMPLE_YEAR} income record(s) for {email}.")

        created = 0
        for income_date, description, amount in SAMPLE_INCOMES:
            _, was_created = Income.objects.get_or_create(
                user=user,
                date=income_date,
                description=description,
                defaults={"customer": customer, "amount": amount, "reference": "SAMPLE"},
            )
            created += int(was_created)

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {created} sample income record(s) for {email}; {len(SAMPLE_INCOMES) - created} already existed."
            )
        )
