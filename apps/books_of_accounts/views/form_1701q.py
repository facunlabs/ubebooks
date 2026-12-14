from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404
from django.views.generic import TemplateView

from apps.books_of_accounts.utils.tax import form_1701q_items, quarterly_tax


class Form1701QView(LoginRequiredMixin, TemplateView):
    """Values for BIR Form 1701Q, Schedule II (8% IT rate), laid out like the form."""

    template_name = "books_of_accounts/bir_form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        year, quarter = self.kwargs["year"], self.kwargs["quarter"]
        # The 4th quarter is filed on the annual 1701A, not 1701Q.
        if quarter not in (1, 2, 3):
            raise Http404

        context["year"] = year
        context["quarter"] = quarter
        context["form_name"] = "1701Q"
        context["period"] = f"Quarter {quarter}, {year}"
        context["exemption_item"] = "52"
        form = form_1701q_items(quarterly_tax(self.request.user, year), quarter)  # ty: ignore[invalid-argument-type]

        enter, calculated, amended = "enter", "calculated", "amended"
        context["schedules"] = [
            (
                "Schedule II",
                "For 8% IT Rate",
                [
                    (
                        "47",
                        "Sales/Revenues/Receipts/Fees",
                        "(net of sales returns, allowances and discounts)",
                        form.item_47,
                        enter,
                    ),
                    ("48", "Add: Non-Operating Income", "(specify)", form.item_48, enter),
                    ("49", "Total Income for the quarter", "(Sum of Items 47 and 48)", form.item_49, calculated),
                    (
                        "50",
                        "Add: Total Taxable Income/(Loss) Previous Quarter",
                        "(Item 51 of previous quarter)",
                        form.item_50,
                        enter,
                    ),
                    (
                        "51",
                        "Cumulative Taxable Income/(Loss) as of This Quarter",
                        "(Sum of Items 49 and 50)",
                        form.item_51,
                        calculated,
                    ),
                    (
                        "52",
                        "Less: Allowable reduction from gross sales/receipts and other non-operating income of "
                        "purely self-employed individuals and/or professionals in the amount of P250,000",
                        "",
                        form.item_52,
                        enter,
                    ),
                    ("53", "Taxable Income/(Loss) To Date", "(Items 51 Less Item 52)", form.item_53, calculated),
                    ("54", "Tax Due", "(Item 53 x 8% Tax Rate) (To Part III, Item 26)", form.item_54, calculated),
                ],
            ),
            (
                "Schedule III",
                "Tax Credits/Payments",
                [
                    ("55", "Prior Year's Excess Credits", "", form.item_55, enter),
                    ("56", "Tax Payment/s for the Previous Quarter/s", "", form.item_56, enter),
                    ("57", "Creditable Tax Withheld for the Previous Quarter/s", "", form.item_57, enter),
                    ("58", "Creditable Tax Withheld per BIR Form No. 2307 for this Quarter", "", form.item_58, enter),
                    (
                        "59",
                        "Tax Paid in Return Previously Filed, if this is an Amended Return",
                        "",
                        form.item_59,
                        amended,
                    ),
                    ("60", "Foreign Tax Credits, if applicable", "", form.item_60, enter),
                    ("61", "Other Tax Credits/Payments", "(specify)", form.item_61, enter),
                    (
                        "62",
                        "Total Tax Credits/Payments",
                        "(Sum of Items 55 to 61) (To Part III, Item 27)",
                        form.item_62,
                        calculated,
                    ),
                    (
                        "63",
                        "Tax Payable/(Overpayment)",
                        "(Item 46 or 54, Less Item 62) (To Part III, Item 28)",
                        form.item_63,
                        calculated,
                    ),
                ],
            ),
        ]
        return context
