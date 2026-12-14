import json

from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import UpdateView
from django_htmx.http import HttpResponseClientRedirect

from apps.invoices.forms import InvoiceForm, InvoiceItemForm
from apps.invoices.models import Invoice, InvoiceItem


class InvoiceEditView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Invoice
    form_class = InvoiceForm
    template_name = "invoices/invoice_edit.html"
    success_url = reverse_lazy("invoice")
    success_message = "Invoice updated successfully"
    context_object_name = "invoice"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["invoice"] = self.object
        context["invoice_item_form"] = InvoiceItemForm()
        context["items"] = [
            {
                "id": item.id,
                "description": item.description,
                "quantity": item.quantity,
                "unit_price": float(item.unit_price),
            }
            for item in self.object.items.all()
        ]
        return context

    def get_queryset(self):
        return Invoice.objects.filter(user=self.request.user).exclude(status=Invoice.Status.PAID)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def form_valid(self, form):
        super().form_valid(form)
        items_json = self.request.POST.get("items_json")
        if items_json:
            try:
                items = json.loads(items_json)
                InvoiceItem.objects.filter(invoice=self.object).delete()
                for item in items:
                    InvoiceItem.objects.create(
                        invoice=self.object,
                        description=item.get("description", ""),
                        quantity=item.get("quantity", 0),
                        unit_price=item.get("unit_price", 0),
                    )
            except Exception:
                pass

        return HttpResponseClientRedirect(str(self.success_url))
