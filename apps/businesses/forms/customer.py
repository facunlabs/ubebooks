from django import forms

from apps.businesses.models import Customer
from apps.core.base import BaseModelForm

from .tin import TINFormMixin


class CustomerForm(TINFormMixin, BaseModelForm):
    class Meta:
        model = Customer
        fields = ["business_name", "personal_name", "email", "tin", "branch_code"]
        widgets = {
            "branch_code": forms.TextInput(attrs={"class": "max-w-32", "inputmode": "numeric"}),
        }
