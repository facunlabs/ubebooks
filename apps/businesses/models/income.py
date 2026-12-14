from decimal import Decimal

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone

from apps.core.base import BaseModel
from apps.core.helper import generate_public_id

from .customer import Customer


def generate_income_id():
    return generate_public_id("inc_")


class Income(BaseModel):
    """Money received; the source of the Cash Receipts Journal and the 8% income tax."""

    public_id = models.CharField(
        max_length=30,
        unique=True,
        default=generate_income_id,
        editable=False,
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="incomes",
        verbose_name="User",
    )
    date = models.DateField(
        default=timezone.now,
        verbose_name="Date received",
    )
    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name="incomes",
        verbose_name="Customer",
    )
    description = models.CharField(
        max_length=255,
        verbose_name="Description",
    )
    reference = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Reference",
        help_text="Invoice, official receipt or transaction number.",
    )
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
        verbose_name="Amount",
    )
    # Set when the income comes from marking an invoice paid; such income is read-only.
    invoice = models.OneToOneField(
        "invoices.Invoice",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        editable=False,
        related_name="income",
        verbose_name="Invoice",
    )

    class Meta:
        ordering = ["-date", "-created_at"]

    @property
    def is_from_invoice(self):
        return self.invoice_id is not None

    def __str__(self):
        return f"{self.date} {self.description}"
