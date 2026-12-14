import logging

from celery import shared_task
from django.conf import settings
from django.core.files.base import ContentFile
from django.template.loader import render_to_string
from weasyprint import HTML

logger = logging.getLogger(__name__)


@shared_task()
def save_pdf(id):
    """Generate and save the PDF file for this invoice using WeasyPrint."""

    from apps.businesses.utils.mappings import PAYMENT_METHOD_TYPE_MAPPING
    from apps.invoices.models import Invoice

    try:
        invoice = Invoice.objects.select_related("user__business__address").get(id=id)
        business = invoice.user.business
        invoice.pdf_status = Invoice.PdfStatus.GENERATING
        invoice.save(skip_pdf_generation=True)

        all_payment_methods = []
        for model, _ in PAYMENT_METHOD_TYPE_MAPPING.values():
            payment_methods = model.objects.filter(business=business)
            all_payment_methods.extend(payment_methods)

        html_content = render_to_string(
            "invoices/pdfs/invoice.html",
            {
                "invoice": invoice,
                "business": business,
                "client": invoice.customer,
                "business_payment_methods": all_payment_methods,
                "font_dir": (settings.BASE_DIR / "static" / "fonts").as_uri(),
            },
        )

        pdf_content = HTML(
            string=html_content,
            base_url=f"{settings.BASE_DIR}/",
        ).write_pdf()

        filename = f"invoice-{invoice.public_id}-{invoice.number}.pdf"

        # Remove the previous PDF so the new one keeps the same name. Uses the storage API
        # (not .path) so it works on both local disk and R2.
        if invoice.pdf and invoice.pdf.name:
            invoice.pdf.storage.delete(invoice.pdf.name)

        invoice.pdf.save(filename, ContentFile(pdf_content), save=False)
        invoice.pdf_status = Invoice.PdfStatus.READY
        invoice.save(skip_pdf_generation=True)
        return {"invoice_id": id, "status": "completed", "pdf_filename": filename}

    except Exception as e:
        logger.error(
            "Error generating PDF for invoice",
            extra={"invoice_id": id, "error": str(e)},
        )
        try:
            invoice = Invoice.objects.get(id=id)
            invoice.pdf_status = Invoice.PdfStatus.FAILED
            invoice.save(skip_pdf_generation=True)
            return {"invoice_id": id, "status": "failed", "error": str(e)}
        except Exception:
            pass
        raise
