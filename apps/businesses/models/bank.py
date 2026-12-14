from django.conf import settings
from django.db import models

from apps.core.base import BaseModel
from apps.core.helper import generate_public_id


def generate_bank_id():
    return generate_public_id("bank_")


class Bank(BaseModel):
    public_id = models.CharField(max_length=30, unique=True, default=generate_bank_id, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="User")
    name = models.CharField(max_length=255, unique=True, verbose_name="Bank name")
    country = models.CharField(max_length=255, verbose_name="Country")
    currency = models.CharField(max_length=3, verbose_name="Currency")
    swift_code = models.CharField(max_length=20, default="", verbose_name="SWIFT code")

    def __str__(self):
        return self.name
