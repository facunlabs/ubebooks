from django import forms

from apps.businesses.models import Supplier
from apps.core.base import BaseModelForm

from .tin import TINFormMixin


class SupplierForm(TINFormMixin, BaseModelForm):
    class Meta:
        model = Supplier
        fields = ["name", "tin", "branch_code"]
        widgets = {
            "branch_code": forms.TextInput(attrs={"class": "max-w-32", "inputmode": "numeric"}),
        }
