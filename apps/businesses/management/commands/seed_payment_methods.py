from django.core.management.base import BaseCommand

from apps.businesses.models import PaymentMethod

# (name, type, recommended)
EXAMPLE_PAYMENT_METHODS = [
    ("Asia United Bank", PaymentMethod.Type.BANK, False),
    ("Banco De Oro (BDO)", PaymentMethod.Type.BANK, False),
    ("Bank of the Philippine Islands (BPI)", PaymentMethod.Type.BANK, False),
    ("Bank Transfer", PaymentMethod.Type.BANK_TRANSFER, True),
    ("China Bank", PaymentMethod.Type.BANK, False),
    ("CIMB Philippines", PaymentMethod.Type.BANK, False),
    ("Coins.ph", PaymentMethod.Type.BANK, False),
    ("GCash", PaymentMethod.Type.MOBILE, False),
    ("Komo Bank", PaymentMethod.Type.BANK, False),
    ("Landbank of the Philippines", PaymentMethod.Type.BANK, False),
    ("Maya", PaymentMethod.Type.MOBILE, False),
    ("Maybank", PaymentMethod.Type.BANK, False),
    ("Metropolitan Bank of the Philippines", PaymentMethod.Type.BANK, False),
    ("PayPal", PaymentMethod.Type.EMAIL, False),
    ("Philippine National Bank (PNB)", PaymentMethod.Type.BANK, False),
    ("Rizal Commercial Banking Corporation", PaymentMethod.Type.BANK, False),
    ("SEA Bank", PaymentMethod.Type.BANK, False),
    ("Security Bank", PaymentMethod.Type.BANK, False),
    ("ShopeePay-SEA", PaymentMethod.Type.BANK, False),
    ("Tonik Bank", PaymentMethod.Type.BANK, False),
    ("Union Digital Bank", PaymentMethod.Type.BANK, False),
    ("UnionBank of the Philippines", PaymentMethod.Type.BANK, False),
    ("Uno Bank", PaymentMethod.Type.BANK, False),
    ("Wise", PaymentMethod.Type.BANK_TRANSFER, False),
]


class Command(BaseCommand):
    help = "Seed example payment methods as reference data."

    def handle(self, *args, **options):
        created = 0
        for name, method_type, recommended in EXAMPLE_PAYMENT_METHODS:
            _, was_created = PaymentMethod.objects.get_or_create(
                name=name,
                defaults={"type": method_type, "recommended": recommended},
            )
            created += int(was_created)

        skipped = len(EXAMPLE_PAYMENT_METHODS) - created
        self.stdout.write(self.style.SUCCESS(f"Seeded {created} payment method(s); {skipped} already existed."))
