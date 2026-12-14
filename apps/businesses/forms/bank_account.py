from django import forms

from apps.businesses.models import Bank, BankAccount
from apps.core.base import BaseModelForm


class BankAccountForm(BaseModelForm):
    class Meta:
        model = BankAccount
        fields = ["bank", "account_number"]

    bank = forms.ModelChoiceField(queryset=Bank.objects.none(), required=True)

    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)
        if user is not None:
            self.fields["bank"].queryset = Bank.objects.filter(user=user)  # ty: ignore[missing-attribute]
