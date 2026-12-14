from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import FileResponse, HttpResponse
from django.shortcuts import get_object_or_404
from django.views import View

from apps.invoices.models import Invoice


class InvoicePDFView(LoginRequiredMixin, View):
    def get(self, request, public_id):
        invoice = get_object_or_404(Invoice, public_id=public_id, user=request.user)

        if invoice.pdf and invoice.pdf.name and invoice.pdf.storage.exists(invoice.pdf.name):
            return FileResponse(
                invoice.pdf.open("rb"),
                filename=f"invoice-{invoice.public_id}-{invoice.number}.pdf",
                content_type="application/pdf",
            )

        if invoice.pdf_status in (Invoice.PdfStatus.PENDING, Invoice.PdfStatus.GENERATING):
            return HttpResponse("PDF is still being generated.", status=202)

        return HttpResponse("PDF is not available.", status=404)
