from django.db import models

from apps.core.base import BaseModel
from apps.core.helper import generate_public_id

from .business import Business


class PaymentMethod(BaseModel):
    class Type(models.TextChoices):
        BANK = "bank", "Bank"
        EMAIL = "email", "Email"
        MOBILE = "mobile", "Mobile"
        URL = "url", "URL"
        BANK_TRANSFER = "bank_transfer", "Bank Transfer"

    name = models.CharField(max_length=100, unique=True, verbose_name="Name")
    type = models.CharField(max_length=15, choices=Type.choices, verbose_name="Type")
    recommended = models.BooleanField(default=False, verbose_name="Recommended")

    def __str__(self):
        return self.name


def generate_payment_method_id():
    return generate_public_id("pay_")


class BaseBusinessPaymentMethod(BaseModel):
    public_id = models.CharField(max_length=30, unique=True, default=generate_payment_method_id, editable=False)
    business = models.ForeignKey(Business, on_delete=models.CASCADE, verbose_name="Business")

    def get_type_display(self):
        type_map = {
            "businessbankpaymentmethod": PaymentMethod.Type.BANK.label,
            "businessemailpaymentmethod": PaymentMethod.Type.EMAIL.label,
            "businessmobilepaymentmethod": PaymentMethod.Type.MOBILE.label,
            "businessurlpaymentmethod": PaymentMethod.Type.URL.label,
            "businessbanktransferpaymentmethod": PaymentMethod.Type.BANK_TRANSFER.label,
        }
        return type_map.get(self._meta.model_name, "Unknown")

    def get_type_constant(self):
        type_map = {
            "businessbankpaymentmethod": PaymentMethod.Type.BANK,
            "businessemailpaymentmethod": PaymentMethod.Type.EMAIL,
            "businessmobilepaymentmethod": PaymentMethod.Type.MOBILE,
            "businessurlpaymentmethod": PaymentMethod.Type.URL,
            "businessbanktransferpaymentmethod": PaymentMethod.Type.BANK_TRANSFER,
        }
        return type_map.get(self._meta.model_name, "UNKNOWN")

    class Meta:
        abstract = True


class BusinessBankPaymentMethod(BaseBusinessPaymentMethod):
    account_name = models.CharField(max_length=100, verbose_name="Account name")
    account_number = models.CharField(max_length=50, verbose_name="Account number")

    def __str__(self):
        return f"{self.account_name} – {self.account_number}"


class BusinessEmailPaymentMethod(BaseBusinessPaymentMethod):
    email = models.EmailField(verbose_name="Email")

    def __str__(self):
        return self.email


class BusinessMobilePaymentMethod(BaseBusinessPaymentMethod):
    account_name = models.CharField(max_length=100, verbose_name="Account name")
    mobile_number = models.CharField(max_length=15, verbose_name="Mobile number")

    def __str__(self):
        return f"{self.account_name} – {self.mobile_number}"


class BusinessURLPaymentMethod(BaseBusinessPaymentMethod):
    url = models.URLField(verbose_name="URL")

    def __str__(self):
        return self.url


class BusinessBankTransferPaymentMethod(BaseBusinessPaymentMethod):
    bank_name = models.CharField(max_length=100, verbose_name="Bank name")
    account_name = models.CharField(max_length=100, verbose_name="Account name")
    account_number = models.CharField(max_length=50, verbose_name="Account number")
    swift_code = models.CharField(max_length=15, verbose_name="SWIFT code")
