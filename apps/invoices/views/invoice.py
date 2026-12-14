from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView

from apps.invoices.models import Invoice


class InvoiceView(LoginRequiredMixin, ListView):
    model = Invoice
    template_name = "invoices/invoice.html"
    context_object_name = "invoices"
    paginate_by = 20

    def get_queryset(self):
        return Invoice.objects.filter(user=self.request.user).order_by("-number")
