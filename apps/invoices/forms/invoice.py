from datetime import timedelta

from django import forms
from django.db.models import Max
from django.utils import timezone

from apps.businesses.models.customer import Customer
from apps.core.base import BaseModelForm
from apps.invoices.models import Invoice


class InvoiceForm(BaseModelForm):
    class Meta:
        model = Invoice
        fields = [
            "number",
            "date",
            "due_date",
            "customer",
        ]
        widgets = {
            "number": forms.NumberInput(attrs={"class": "max-w-72"}),
            "date": forms.DateInput(attrs={"type": "date", "class": "max-w-72"}),
            "due_date": forms.DateInput(attrs={"type": "date", "class": "max-w-72"}),
            "customer": forms.Select(attrs={"class": "max-w-72"}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user", None)
        self.user = user
        super().__init__(*args, **kwargs)

        if user is not None:
            customer_qs = Customer.objects.filter(user=user)
            self.fields["customer"].queryset = customer_qs  # ty: ignore[missing-attribute]
            if customer_qs.exists():
                self.initial["customer"] = customer_qs.first()

        if not self.instance.pk:
            if user is not None:
                last = Invoice.objects.filter(user=user).aggregate(Max("number"))["number__max"] or 0
                self.initial["number"] = last + 1

            self.initial["date"] = timezone.now().date()
            self.initial["due_date"] = timezone.now().date() + timedelta(days=5)

    def clean(self):
        super().clean()
        number = self.cleaned_data.get("number")

        if number and self.user:
            existing = Invoice.objects.filter(user=self.user, number=number)
            if self.instance.pk:
                existing = existing.exclude(pk=self.instance.pk)

            if existing.exists():
                self.add_error("number", f"Invoice number {number} already exists.")


class InvoiceMarkPaidForm(BaseModelForm):
    """Records when the invoice was paid."""

    class Meta:
        model = Invoice
        fields = ["paid_at"]
        widgets = {
            "paid_at": forms.DateTimeInput(
                attrs={"type": "datetime-local", "class": "max-w-72"},
                format="%Y-%m-%dT%H:%M",
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["paid_at"].required = True
        if not self.instance.paid_at:
            self.initial["paid_at"] = timezone.localtime().strftime("%Y-%m-%dT%H:%M")
