from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum
from django.db.models.functions import ExtractQuarter, ExtractYear
from django.views.generic import ListView

from apps.books_of_accounts.reports import BookPdfMixin
from apps.businesses.models import Expense


class CashDisbursementsJournalView(LoginRequiredMixin, ListView):
    """
    Cash Disbursements Journal.

    Lists expenses (source of truth for money paid out) with the BIR
    Purchase Journal columns the Expense model has so far (CBA #3d).
    """

    model = Expense
    template_name = "books_of_accounts/cash_disbursements_journal.html"
    context_object_name = "expenses"

    def get_queryset(self):
        qs = Expense.objects.filter(user=self.request.user).select_related("supplier").order_by("-date", "-created_at")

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
            Expense.objects.filter(user=self.request.user)
            .annotate(year=ExtractYear("date"))
            .values_list("year", flat=True)
            .distinct()
            .order_by("-year")
        )
        context["available_years"] = list(available_years)

        selected_year = self.request.GET.get("year")
        context["selected_year"] = int(selected_year) if selected_year and selected_year.isdigit() else None

        context["total_amount"] = self.object_list.aggregate(total=Sum("amount"))["total"] or 0

        return context


class CashDisbursementsJournalPdfView(BookPdfMixin, CashDisbursementsJournalView):
    """Cash Disbursements Journal as a PDF."""

    pdf_template_name = "books_of_accounts/pdfs/cash_disbursements_journal.html"
    pdf_title = "Cash Disbursements Journal"
    pdf_filename = "cash-disbursements-journal"
