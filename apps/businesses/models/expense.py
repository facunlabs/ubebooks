from decimal import Decimal

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone

from apps.core.base import BaseModel
from apps.core.helper import generate_public_id

from .supplier import Supplier


def generate_expense_id():
    return generate_public_id("exp_")


class Expense(BaseModel):
    public_id = models.CharField(
        max_length=30,
        unique=True,
        default=generate_expense_id,
        editable=False,
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="expenses",
        verbose_name="User",
    )
    date = models.DateField(
        default=timezone.now,
        verbose_name="Date",
    )
    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="expenses",
        verbose_name="Supplier",
    )
    description = models.CharField(
        max_length=255,
        verbose_name="Description",
    )
    reference = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Reference",
        help_text="Supplier's invoice or receipt number.",
    )
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
        verbose_name="Amount",
    )

    class Meta:
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return f"{self.date} {self.description}"
