from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum
from django.db.models.functions import ExtractQuarter, ExtractYear
from django.views.generic import ListView

from apps.books_of_accounts.reports import BookPdfMixin
from apps.businesses.models import Income


class CashReceiptsJournalView(LoginRequiredMixin, ListView):
    """
    Cash Receipts Journal.

    Lists income (source of truth for money received).
    """

    model = Income
    template_name = "books_of_accounts/cash_receipts_journal.html"
    context_object_name = "incomes"

    def get_queryset(self):
        qs = Income.objects.filter(user=self.request.user).select_related("customer").order_by("-date")

        year = self.request.GET.get("year")
        if year and year.isdigit():
            qs = qs.filter(date__year=int(year))

        quarter = self.request.GET.get("quarter")
        if quarter in {"1", "2", "3", "4"}:
            qs = qs.annotate(q=ExtractQuarter("date")).filter(q=int(quarter))

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        available_years = (
            Income.objects.filter(user=self.request.user)
            .annotate(year=ExtractYear("date"))
            .values_list("year", flat=True)
            .distinct()
            .order_by("-year")
        )
        context["available_years"] = list(available_years)

        selected_year = self.request.GET.get("year")
        context["selected_year"] = int(selected_year) if selected_year and selected_year.isdigit() else None

        return context


class CashReceiptsJournalPdfView(BookPdfMixin, CashReceiptsJournalView):
    """Cash Receipts Journal as a PDF."""

    pdf_template_name = "books_of_accounts/pdfs/cash_receipts_journal.html"
    pdf_title = "Cash Receipts Journal"
    pdf_filename = "cash-receipts-journal"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total_amount"] = self.object_list.aggregate(total=Sum("amount"))["total"] or 0
        return context
