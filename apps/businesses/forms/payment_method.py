from django import forms

from apps.businesses.models import (
    BusinessBankPaymentMethod,
    BusinessBankTransferPaymentMethod,
    BusinessEmailPaymentMethod,
    BusinessMobilePaymentMethod,
    BusinessURLPaymentMethod,
)
from apps.core.base import BaseModelForm


class BaseBusinessPaymentMethodForm(BaseModelForm):
    def __init__(self, *args, business=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.business = business

    def save(self, commit=True):
        instance = super().save(commit=False)
        instance.business = self.business
        if commit:
            instance.save()
        return instance


class BusinessBankPaymentMethodForm(BaseBusinessPaymentMethodForm):
    class Meta:
        model = BusinessBankPaymentMethod
        fields = ["account_name", "account_number"]


class BusinessEmailPaymentMethodForm(BaseBusinessPaymentMethodForm):
    class Meta:
        model = BusinessEmailPaymentMethod
        fields = ["email"]


class BusinessMobilePaymentMethodForm(BaseBusinessPaymentMethodForm):
    class Meta:
        model = BusinessMobilePaymentMethod
        fields = ["account_name", "mobile_number"]


class BusinessURLPaymentMethodForm(BaseBusinessPaymentMethodForm):
    url = forms.URLField(assume_scheme="https", label="URL")

    class Meta:
        model = BusinessURLPaymentMethod
        fields = ["url"]


class BusinessBankTransferPaymentMethodForm(BaseBusinessPaymentMethodForm):
    class Meta:
        model = BusinessBankTransferPaymentMethod
        fields = ["bank_name", "account_name", "account_number", "swift_code"]
