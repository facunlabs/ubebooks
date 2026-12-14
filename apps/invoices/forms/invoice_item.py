from django import forms

from apps.core.base import BaseModelForm
from apps.invoices.models import InvoiceItem


class InvoiceItemForm(BaseModelForm):
    class Meta:
        model = InvoiceItem
        fields = [
            "description",
            "quantity",
            "unit_price",
        ]
        widgets = {
            "description": forms.Textarea(
                attrs={
                    "x-model": "description",
                    "rows": 2,
                }
            ),
            "quantity": forms.NumberInput(
                attrs={
                    "class": "max-w-32",
                    "x-model": "quantity",
                }
            ),
            "unit_price": forms.NumberInput(
                attrs={
                    "class": "max-w-32",
                    "x-model": "unit_price",
                }
            ),
        }
