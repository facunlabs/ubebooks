from django import forms
from django.utils import timezone

from apps.businesses.models import Customer, Income
from apps.core.base import BaseModelForm


class IncomeForm(BaseModelForm):
    class Meta:
        model = Income
        fields = ["date", "customer", "description", "reference", "amount"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date", "class": "max-w-72"}),
            "customer": forms.Select(attrs={"class": "max-w-72"}),
            "amount": forms.NumberInput(attrs={"class": "max-w-72", "step": "0.01", "min": "0.01"}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)
        # Only the user's own customers can be picked.
        self.fields["customer"].queryset = Customer.objects.filter(user=user) if user else Customer.objects.none()  # ty: ignore[missing-attribute]
        if not self.instance.pk:
            self.initial["date"] = timezone.now().date()
