from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404
from django.views.generic import ListView

from apps.invoices.models import Invoice, InvoiceItem


class InvoiceItemListView(LoginRequiredMixin, ListView):
    model = InvoiceItem
    template_name = "invoices/invoice_items_table.html"
    context_object_name = "items"

    def get_queryset(self):
        return InvoiceItem.objects.select_related("invoice").filter(
            invoice__public_id=self.kwargs["public_id"], invoice__user=self.request.user
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["invoice"] = get_object_or_404(Invoice, public_id=self.kwargs["public_id"], user=self.request.user)
        return context
