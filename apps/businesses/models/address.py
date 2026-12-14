from django.db import models

from apps.core.base import BaseModel
from apps.core.helper import generate_public_id


def generate_address_id():
    return generate_public_id("addr_")


class Address(BaseModel):
    public_id = models.CharField(
        max_length=30,
        unique=True,
        default=generate_address_id,
        editable=False,
    )
    street_address = models.CharField(max_length=255, verbose_name="Street address")
    postal_code = models.CharField(max_length=20, verbose_name="Postal code")
    city = models.CharField(max_length=100, verbose_name="City")
    state_or_province = models.CharField(max_length=100, verbose_name="State or province")
    country = models.CharField(max_length=100, verbose_name="Country")

    def __str__(self):
        return f"{self.street_address}, {self.postal_code} {self.city}, {self.country}"
