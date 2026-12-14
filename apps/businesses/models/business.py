from django.conf import settings
from django.db import models

from apps.core.base import BaseModel
from apps.core.helper import generate_public_id

from .address import Address
from .tin import TINMixin


def generate_business_id():
    return generate_public_id("biz_")


class Business(TINMixin, BaseModel):
    public_id = models.CharField(
        max_length=30,
        unique=True,
        default=generate_business_id,
        editable=False,
    )
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="business",
        verbose_name="User",
    )
    name = models.CharField(
        max_length=255,
        verbose_name="Registered name",
    )
    personal_name = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name="Personal name",
    )
    address = models.OneToOneField(
        Address,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Address",
    )
    is_vat_registered = models.BooleanField(
        default=False,
        verbose_name="VAT registered",
    )

    @property
    def tin_display(self):
        """BIR report header format, e.g. NON-VAT REG TIN: 123-456-789-00000"""
        if not self.tin:
            return ""
        vat_label = "VAT REG TIN" if self.is_vat_registered else "NON-VAT REG TIN"
        return f"{vat_label}: {self.formatted_tin}"

    @property
    def missing_bir_fields(self):
        """Fields BIR reports need in their header (CBA #4a–c); empty when the business is complete."""
        missing = []
        if not self.name:
            missing.append("registered name")
        if not self.address:
            missing.append("registered address")
        if not self.tin:
            missing.append("TIN")
        return missing

    def __str__(self):
        return self.name
