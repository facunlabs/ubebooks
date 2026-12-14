from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.utils import timezone
from django.views.generic import UpdateView, View
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.models import Income
from apps.invoices.forms import InvoiceMarkPaidForm
from apps.invoices.models import Invoice


def _detail_url(invoice):
    return reverse("invoice_detail", kwargs={"public_id": invoice.public_id})


class InvoiceIssueView(LoginRequiredMixin, View):
    """Draft -> pending (issued to the customer)."""

    def post(self, request, public_id):
        invoice = get_object_or_404(Invoice, public_id=public_id, user=request.user, status=Invoice.Status.DRAFT)
        invoice.status = Invoice.Status.PENDING
        invoice.save()
        messages.success(request, "Invoice issued")
        return HttpResponseClientRedirect(_detail_url(invoice))


class InvoiceMarkPaidView(LoginRequiredMixin, UpdateView):
    """Draft/pending -> paid, recording when it was paid."""

    form_class = InvoiceMarkPaidForm
    template_name = "invoices/invoice_mark_paid.html"
    context_object_name = "invoice"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        return Invoice.objects.filter(
            user=self.request.user,
            status__in=[Invoice.Status.DRAFT, Invoice.Status.PENDING],
        )

    def form_valid(self, form):
        form.instance.status = Invoice.Status.PAID
        with transaction.atomic():
            invoice = form.save()
            # The income, not the invoice, is what the books and the income tax read.
            Income.objects.create(
                user=invoice.user,
                date=timezone.localdate(invoice.paid_at),
                customer=invoice.customer,
                description=f"Invoice {invoice.invoice_number_display}",
                reference=invoice.invoice_number_display,
                amount=invoice.total_amount_due,
                invoice=invoice,
            )
        messages.success(self.request, "Invoice marked as paid")
        return HttpResponseClientRedirect(_detail_url(self.object))
