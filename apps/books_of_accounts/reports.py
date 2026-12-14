from django.conf import settings
from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import redirect
from django.template.loader import render_to_string
from django.utils import timezone
from weasyprint import HTML

from apps.businesses.models import Business


class BookPdfMixin:
    """Turns a book's ListView into a PDF download."""

    pdf_template_name = None
    pdf_title = None
    pdf_filename = None

    def get(self, request, *args, **kwargs):
        # One business per user: it's the taxpayer named in the report header.
        business = Business.objects.filter(user=request.user).select_related("address").first()
        missing = business.missing_bir_fields if business else ["business"]
        if missing:
            messages.error(request, f"Add your {', '.join(missing)} before downloading BIR books.")
            return redirect(request.resolver_match.url_name.removesuffix("_pdf"))
        self.business = business
        return super().get(request, *args, **kwargs)  # ty: ignore[missing-attribute]

    def render_to_response(self, context, **response_kwargs):
        context.update(
            {
                "business": self.business,
                "report_title": self.pdf_title,
                "period": self.get_period_label(),
                "software_name": settings.SITE_NAME,
                "software_version": settings.SOFTWARE_VERSION,
                "generated_by": self.request.user,  # ty: ignore[missing-attribute]
                "generated_at": timezone.localtime(),
                "font_dir": (settings.BASE_DIR / "static" / "fonts").as_uri(),
            }
        )
        html = render_to_string(self.pdf_template_name, context)  # ty: ignore[invalid-argument-type]
        pdf = HTML(string=html, base_url=f"{settings.BASE_DIR}/").write_pdf()

        response = HttpResponse(pdf, content_type="application/pdf")
        # inline: opens in the browser's PDF viewer (like invoices); the filename is used if the user saves it
        response["Content-Disposition"] = f'inline; filename="{self.get_pdf_filename()}"'
        return response

    def get_period(self):
        """(year, quarter) from the same GET filters the list view uses; either may be None."""
        year = self.request.GET.get("year")  # ty: ignore[missing-attribute]
        quarter = self.request.GET.get("quarter")  # ty: ignore[missing-attribute]
        return (
            year if year and year.isdigit() else None,
            quarter if quarter in {"1", "2", "3", "4"} else None,
        )

    def get_period_label(self):
        year, quarter = self.get_period()
        if year and quarter:
            return f"Q{quarter} {year}"
        if year:
            return year
        if quarter:
            return f"Q{quarter}, all years"
        return "All dates"

    def get_pdf_filename(self):
        year, quarter = self.get_period()
        parts = [self.pdf_filename, year, f"q{quarter}" if quarter else None]
        return "-".join(p for p in parts if p) + ".pdf"
