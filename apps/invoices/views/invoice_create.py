import json

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.models import Business
from apps.invoices.forms import InvoiceForm, InvoiceItemForm
from apps.invoices.models import Invoice, InvoiceItem


class InvoiceCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Invoice
    form_class = InvoiceForm
    template_name = "invoices/invoice_create.html"
    success_url = reverse_lazy("invoice")
    success_message = "Invoice created successfully"

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated and not Business.objects.filter(user=request.user).exists():
            messages.info(request, "Set up your business before creating invoices.")
            return redirect("business")
        return super().dispatch(request, *args, **kwargs)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["invoice"] = self.object
        context["invoice_item_form"] = InvoiceItemForm()
        return context

    def form_valid(self, form):
        form.instance.user = self.request.user
        super().form_valid(form)
        items_json = self.request.POST.get("items_json")
        if items_json:
            try:
                items = json.loads(items_json)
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
