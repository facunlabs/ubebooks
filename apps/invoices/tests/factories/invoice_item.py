from decimal import Decimal

from factory import Faker, SubFactory
from factory.django import DjangoModelFactory

from apps.invoices.models import InvoiceItem

from .invoice import InvoiceFactory


class InvoiceItemFactory(DjangoModelFactory):
    class Meta:
        model = InvoiceItem

    invoice = SubFactory(InvoiceFactory)
    description = Faker("sentence", nb_words=3)
    quantity = 1
    unit_price = Decimal("1000.00")
