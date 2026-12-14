from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView

from apps.invoices.forms import InvoiceMarkPaidForm
from apps.invoices.models import Invoice


class InvoiceDetailView(LoginRequiredMixin, DetailView):
    model = Invoice
    template_name = "invoices/invoice_detail.html"
    context_object_name = "invoice"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        return Invoice.objects.filter(user=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["items"] = self.object.items.all()
        if self.object.can_mark_paid:
            context["mark_paid_form"] = InvoiceMarkPaidForm(instance=self.object)
        return context
