from django.conf import settings
from django.db import models

from apps.core.base import BaseModel
from apps.core.helper import generate_public_id

from .address import Address
from .tin import TINMixin


def generate_customer_id():
    return generate_public_id("cus_")


class Customer(TINMixin, BaseModel):
    public_id = models.CharField(max_length=30, unique=True, default=generate_customer_id, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="User")
    business_name = models.CharField(max_length=255, verbose_name="Business name")
    personal_name = models.CharField(max_length=255, null=True, blank=True, verbose_name="Personal name")
    email = models.EmailField(null=True, blank=True, verbose_name="Email")
    address = models.OneToOneField(Address, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Address")

    def __str__(self):
        return self.business_name
