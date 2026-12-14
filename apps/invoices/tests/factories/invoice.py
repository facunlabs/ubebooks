from decimal import Decimal
from typing import Any

from django.utils import timezone
from factory import LazyFunction, SelfAttribute, Sequence, SubFactory
from factory.django import DjangoModelFactory

from apps.businesses.tests.factories import CustomerFactory
from apps.invoices.models import Invoice
from apps.users.tests.factories import UserFactory


class InvoiceFactory(DjangoModelFactory):
    class Meta:
        model = Invoice

    user = SubFactory(UserFactory)
    customer = SubFactory(CustomerFactory, user=SelfAttribute("..user"))
    number = Sequence(lambda n: n + 1)
    date = LazyFunction(timezone.localdate)
    total_amount_due = Decimal("1000.00")

    @classmethod
    def _create(cls, model_class: type[Invoice], *args: Any, **kwargs: Any) -> Invoice:
        # Skip PDF generation: Invoice.save() queues a WeasyPrint render otherwise.
        invoice = model_class(*args, **kwargs)
        invoice.save(skip_pdf_generation=True)
        return invoice
