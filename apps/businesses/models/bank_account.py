from django.db import models

from apps.core.base import BaseModel
from apps.core.helper import generate_public_id

from .bank import Bank


def generate_bank_account_id():
    return generate_public_id("acct_")


class BankAccount(BaseModel):
    public_id = models.CharField(max_length=30, unique=True, default=generate_bank_account_id, editable=False)
    bank = models.ForeignKey(Bank, on_delete=models.CASCADE, verbose_name="Bank")
    account_number = models.CharField(max_length=20, unique=True, verbose_name="Account number")

    def __str__(self):
        return self.account_number
