from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import DeleteView
from django_htmx.http import HttpResponseClientRedirect

from apps.invoices.models import Invoice


class InvoiceDeleteView(LoginRequiredMixin, DeleteView):
    model = Invoice
    template_name = "invoices/invoice_delete.html"
    success_url = reverse_lazy("invoice")
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        return Invoice.objects.filter(user=self.request.user).exclude(status=Invoice.Status.PAID)

    def delete(self, request, *args, **kwargs):
        super().delete(request, *args, **kwargs)
        messages.success(request, "Invoice deleted successfully")
        return HttpResponseClientRedirect(str(self.success_url))
