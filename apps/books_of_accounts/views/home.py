from datetime import datetime

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models.functions import ExtractYear
from django.utils import timezone
from django.views.generic import TemplateView

from apps.books_of_accounts.utils.tax import filing_deadline, quarterly_tax
from apps.businesses.models import Income


class HomeView(LoginRequiredMixin, TemplateView):
    template_name = "books_of_accounts/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Get available years from income dates
        available_years = (
            Income.objects.filter(user=self.request.user)
            .annotate(year=ExtractYear("date"))
            .values_list("year", flat=True)
            .distinct()
            .order_by("-year")
        )

        # Get selected year from GET parameter, default to latest available year
        if available_years:
            default_year = available_years[0]  # Latest year
        else:
            default_year = datetime.now().year

        selected_year = self.request.GET.get("year")
        if selected_year:
            try:
                selected_year = int(selected_year)
            except ValueError:
                selected_year = default_year
        else:
            selected_year = default_year

        quarters = quarterly_tax(self.request.user, selected_year)  # ty: ignore[invalid-argument-type]

        today = timezone.localdate()
        current_quarter = (today.month - 1) // 3 + 1 if selected_year == today.year else None
        deadlines = {q.quarter: filing_deadline(selected_year, q.quarter) for q in quarters}
        upcoming = [d for d in deadlines.values() if d >= today]
        next_deadline = min(upcoming) if upcoming else None
        context["quarterly_totals"] = [
            {
                "quarter": q.quarter,
                "total": q.total,
                "deadline": deadlines[q.quarter],
                "days_left": (deadlines[q.quarter] - today).days,
                "is_current": q.quarter == current_quarter,
                "is_next_deadline": deadlines[q.quarter] == next_deadline,
            }
            for q in quarters
        ]
        context["selected_year"] = selected_year
        context["available_years"] = list(available_years)
        for q in quarters:
            context[f"tax_due_q{q.quarter}"] = q.tax_payable
            context[f"cumulative_q{q.quarter}"] = q.cumulative
            context[f"taxable_q{q.quarter}"] = q.taxable
        return context
