from django.conf import settings
from django.db import models

from apps.core.base import BaseModel
from apps.core.helper import generate_public_id

from .address import Address
from .tin import TINMixin


def generate_supplier_id():
    return generate_public_id("sup_")


class Supplier(TINMixin, BaseModel):
    """Who expenses are paid to. Feeds the Cash Disbursements Journal (BIR CBA #3d: supplier TIN, name, address)."""

    public_id = models.CharField(
        max_length=30,
        unique=True,
        default=generate_supplier_id,
        editable=False,
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name="User",
    )
    name = models.CharField(
        max_length=255,
        verbose_name="Registered name",
    )
    address = models.OneToOneField(
        Address,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Address",
    )

    def __str__(self):
        return self.name
