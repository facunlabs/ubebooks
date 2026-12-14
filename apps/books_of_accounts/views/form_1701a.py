from decimal import Decimal

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

from apps.books_of_accounts.utils.tax import form_1701a_items, quarterly_tax


class Form1701AView(LoginRequiredMixin, TemplateView):
    """Values for BIR Form 1701A (annual), Part IV.B (8% IT rate) and IV.C, laid out like the form."""

    template_name = "books_of_accounts/bir_form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        year = self.kwargs["year"]
        form = form_1701a_items(quarterly_tax(self.request.user, year))  # ty: ignore[invalid-argument-type]

        enter, calculated, amended = "enter", "calculated", "amended"
        context["year"] = year
        context["form_name"] = "1701A"
        context["period"] = f"Annual return, {year}"
        context["exemption_item"] = "54"
        context["schedules"] = [
            (
                "Part IV.B",
                "For 8% Income Tax Rate (Those whose sales/receipts/others did not exceed P3M and opted at the "
                "initial quarter for this rate)",
                [
                    ("47", "Sales/Revenues/Receipts/Fees", "", form.item_47, enter),
                    ("48", "Less: Sales Returns, Allowances and Discounts", "", form.item_48, enter),
                    ("49", "Net Sales/Revenues/Receipts/Fees", "(Item 47 Less Item 48)", form.item_49, calculated),
                    ("50", "Add: Other Non-Operating Income", "(specify)", Decimal(0), enter),
                    ("51", "Add: Other Non-Operating Income", "(specify)", Decimal(0), enter),
                    ("52", "Total Other Non-operating Income", "(Sum of Items 50 and 51)", form.item_52, calculated),
                    ("53", "Total Taxable Income", "(Sum of Items 49 and 52)", form.item_53, calculated),
                    (
                        "54",
                        "Less: Allowable reduction from gross sales/receipts and other non-operating income of "
                        "PURELY self-employed individuals and/or professionals in the amount of P250,000",
                        "",
                        form.item_54,
                        enter,
                    ),
                    ("55", "Taxable Income/(Loss)", "(Item 53 Less Item 54)", form.item_55, calculated),
                    (
                        "56",
                        "Tax Due",
                        "(Item 55 x 8% Income Tax Rate) (To Part II - Item 20)",
                        form.item_56,
                        calculated,
                    ),
                ],
            ),
            (
                "Part IV.C",
                "Tax Credits/Payments (attach proof)",
                [
                    ("57", "Prior Year's Excess Credits", "", form.item_57, enter),
                    ("58", "Tax Payments for the First Three (3) Quarters", "", form.item_58, enter),
                    ("59", "Creditable Tax Withheld for the First Three (3) Quarters", "", form.item_59, enter),
                    (
                        "60",
                        "Creditable Tax Withheld per BIR Form No. 2307 for the 4th Quarter",
                        "",
                        form.item_60,
                        enter,
                    ),
                    (
                        "61",
                        "Tax Paid in Return Previously Filed, if this is an Amended Return",
                        "",
                        form.item_61,
                        amended,
                    ),
                    ("62", "Foreign Tax Credits, if applicable", "", form.item_62, enter),
                    ("63", "Other Tax Credits/Payments", "(specify)", form.item_63, enter),
                    (
                        "64",
                        "Total Tax Credits/Payments",
                        "(Sum of Items 57 to 63) (To Item 21)",
                        form.item_64,
                        calculated,
                    ),
                    (
                        "65",
                        "Net Tax Payable/(Overpayment)",
                        "(Item 46 OR 56 Less Item 64) (To Part II - Item 22)",
                        form.item_65,
                        calculated,
                    ),
                ],
            ),
        ]
        return context
