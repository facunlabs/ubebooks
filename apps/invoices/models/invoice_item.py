from django.db import models
from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver

from apps.core.helper import generate_public_id

from .invoice import Invoice


def generate_invoice_item_id():
    return generate_public_id("item_")


class InvoiceItem(models.Model):
    public_id = models.CharField(
        max_length=30,
        unique=True,
        default=generate_invoice_item_id,
        editable=False,
    )
    invoice = models.ForeignKey(
        Invoice,
        related_name="items",
        on_delete=models.CASCADE,
    )
    description = models.CharField(
        max_length=255,
        verbose_name="Description",
    )
    quantity = models.PositiveIntegerField(
        default=1,
        verbose_name="Quantity",
    )
    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Unit price",
    )

    @property
    def amount(self):
        return self.quantity * self.unit_price


@receiver([post_save, post_delete], sender=InvoiceItem)
def update_invoice_total(sender, instance, **kwargs):
    if kwargs.get("raw"):
        return
    instance.invoice.update_total_amount_due()
