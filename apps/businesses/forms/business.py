from django import forms

from apps.businesses.models import Business
from apps.core.base import BaseModelForm

from .tin import TINFormMixin


class BusinessForm(TINFormMixin, BaseModelForm):
    class Meta:
        model = Business
        fields = ["name", "personal_name", "is_vat_registered", "tin", "branch_code"]
        widgets = {
            "branch_code": forms.TextInput(attrs={"class": "max-w-32", "inputmode": "numeric"}),
        }

    def __init__(self, *args, **kwargs):
        kwargs.pop("user", None)
        super().__init__(*args, **kwargs)
