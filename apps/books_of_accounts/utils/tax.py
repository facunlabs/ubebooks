"""8% income tax option: quarterly figures and BIR Form 1701Q values.

The calculations are pure functions (no database) so they can be unit-tested directly;
the Home and 1701Q pages call these same functions.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from typing import TYPE_CHECKING, Annotated

from django.db.models import Sum
from django.db.models.functions import ExtractQuarter
from pydantic import BaseModel, ConfigDict, Field, TypeAdapter

from apps.businesses.models import Income

if TYPE_CHECKING:
    from apps.users.models import CustomUser

# 8% income tax option: 8% of cumulative gross receipts in excess of ₱250,000.
EXEMPTION = Decimal("250000")
TAX_RATE = Decimal("0.08")

Quarter = Annotated[int, Field(ge=1, le=4)]
Amount = Annotated[Decimal, Field(ge=0)]

# Validates quarterly income passed into compute_quarterly_tax: quarters 1-4, non-negative amounts.
QuarterlyTotals = TypeAdapter(dict[Quarter, Amount])


def to_peso(amount: Decimal | int) -> int:
    """Round to whole pesos, half up, the way BIR's eBIRForms rounds computed items."""
    return int(Decimal(amount).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


class QuarterTax(BaseModel):
    model_config = ConfigDict(frozen=True)

    quarter: Quarter
    total: Decimal  # income for the quarter, unrounded
    income: int  # quarter income, rounded to whole pesos
    cumulative: int  # cumulative income as of this quarter
    taxable: Decimal  # cumulative income in excess of the exemption
    tax_payable: int  # tax to pay for this quarter, net of earlier quarters (1701Q item 63)


def compute_quarterly_tax(totals: Mapping[int, Decimal | int]) -> list[QuarterTax]:
    """Quarterly figures from each quarter's income. `totals` maps quarter (1-4) to its income."""
    validated = QuarterlyTotals.validate_python(dict(totals))

    quarters: list[QuarterTax] = []
    cumulative = 0
    paid = 0
    for quarter in range(1, 5):
        total = validated.get(quarter, Decimal(0))
        income = to_peso(total)
        cumulative += income
        taxable = cumulative - EXEMPTION if cumulative > EXEMPTION else Decimal(0)
        tax_payable = to_peso(taxable * TAX_RATE - paid)
        paid += tax_payable
        quarters.append(
            QuarterTax(
                quarter=quarter,
                total=total,
                income=income,
                cumulative=cumulative,
                taxable=taxable,
                tax_payable=tax_payable,
            )
        )
    return quarters


def filing_deadline(year: int, quarter: Quarter) -> date:
    """Deadline for a quarter's return: 1701Q for Q1-Q3 (May 15, Aug 15, Nov 15), and the annual 1701A
    for Q4 (Apr 15 of the next year). BIR moves a deadline that falls on a weekend or holiday to the next
    working day; that isn't applied here."""
    if quarter == 4:
        return date(year + 1, 4, 15)
    return date(year, {1: 5, 2: 8, 3: 11}[quarter], 15)


def quarterly_tax(user: CustomUser, year: int) -> list[QuarterTax]:
    """Quarterly figures for a user's income received in a year."""
    totals = dict(
        Income.objects.filter(user=user, date__year=year)
        .annotate(quarter=ExtractQuarter("date"))
        .values("quarter")
        .annotate(total=Sum("amount"))
        .values_list("quarter", "total")
    )
    return compute_quarterly_tax(totals)


class Form1701QItems(BaseModel):
    """BIR Form 1701Q, Schedule II (8% IT rate) and Schedule III, for one quarter."""

    model_config = ConfigDict(frozen=True)

    item_47: Decimal  # Sales/Revenues/Receipts/Fees
    item_48: Decimal  # Non-Operating Income
    item_49: int  # Total Income for the quarter (47 + 48, rounded)
    item_50: int  # Previous quarter's item 51
    item_51: int  # Cumulative Taxable Income (49 + 50)
    item_52: Decimal  # ₱250,000 allowable reduction
    item_53: Decimal  # Taxable Income To Date (51 - 52)
    item_54: int  # Tax Due (53 x 8%, rounded)
    item_55: Decimal  # Prior Year's Excess Credits
    item_56: int  # Tax Payment/s for the Previous Quarter/s
    item_57: Decimal  # Creditable Tax Withheld for the Previous Quarter/s
    item_58: Decimal  # Creditable Tax Withheld per 2307 for this Quarter
    item_59: Decimal  # Tax Paid in Return Previously Filed (amended returns)
    item_60: Decimal  # Foreign Tax Credits
    item_61: Decimal  # Other Tax Credits/Payments
    item_62: Decimal  # Total Tax Credits/Payments (55 to 61)
    item_63: Decimal  # Tax Payable/(Overpayment) (54 - 62)


def form_1701q_items(quarters: Sequence[QuarterTax], quarter: int) -> Form1701QItems:
    """1701Q values for `quarter` (1-4) from `compute_quarterly_tax` output.

    Same arithmetic as eBIRForms: item 47 keeps centavos; items 49 and 54 are rounded to pesos.
    Item 56 assumes each earlier quarter paid its tax payable.
    """
    current = quarters[quarter - 1]
    item_47 = current.total
    item_48 = Decimal(0)
    item_49 = to_peso(item_47 + item_48)
    item_50 = quarters[quarter - 2].cumulative if quarter > 1 else 0
    item_51 = item_49 + item_50
    item_52 = EXEMPTION
    item_53 = item_51 - item_52
    item_54 = to_peso(max(item_53, Decimal(0)) * TAX_RATE)

    item_55 = Decimal(0)
    item_56 = sum(q.tax_payable for q in quarters[: quarter - 1])
    item_57 = Decimal(0)  # 2307s aren't tracked yet
    item_58 = Decimal(0)
    item_59 = Decimal(0)
    item_60 = Decimal(0)
    item_61 = Decimal(0)
    item_62 = item_55 + item_56 + item_57 + item_58 + item_59 + item_60 + item_61

    return Form1701QItems(
        item_47=item_47,
        item_48=item_48,
        item_49=item_49,
        item_50=item_50,
        item_51=item_51,
        item_52=item_52,
        item_53=item_53,
        item_54=item_54,
        item_55=item_55,
        item_56=item_56,
        item_57=item_57,
        item_58=item_58,
        item_59=item_59,
        item_60=item_60,
        item_61=item_61,
        item_62=item_62,
        item_63=item_54 - item_62,
    )


class Form1701AItems(BaseModel):
    """BIR Form 1701A (annual), Part IV.B (8% IT rate) and IV.C (tax credits/payments), column A."""

    model_config = ConfigDict(frozen=True)

    item_47: Decimal  # Sales/Revenues/Receipts/Fees
    item_48: Decimal  # Less: Sales Returns, Allowances and Discounts
    item_49: int  # Net Sales/Revenues/Receipts/Fees (47 - 48, rounded)
    item_52: Decimal  # Total Other Non-operating Income (50 + 51)
    item_53: int  # Total Taxable Income (49 + 52)
    item_54: Decimal  # ₱250,000 allowable reduction
    item_55: Decimal  # Taxable Income/(Loss) (53 - 54)
    item_56: int  # Tax Due (55 x 8%, rounded)
    item_57: Decimal  # Prior Year's Excess Credits
    item_58: int  # Tax Payments for the First Three (3) Quarters
    item_59: Decimal  # Creditable Tax Withheld for the First Three (3) Quarters
    item_60: Decimal  # Creditable Tax Withheld per 2307 for the 4th Quarter
    item_61: Decimal  # Tax Paid in Return Previously Filed (amended returns)
    item_62: Decimal  # Foreign Tax Credits
    item_63: Decimal  # Other Tax Credits/Payments
    item_64: Decimal  # Total Tax Credits/Payments (57 to 63)
    item_65: Decimal  # Net Tax Payable/(Overpayment) (56 - 64)


def form_1701a_items(quarters: Sequence[QuarterTax]) -> Form1701AItems:
    """1701A values for the year from `compute_quarterly_tax` output (the 4th quarter is filed here, not on 1701Q).

    Same rounding as `form_1701q_items`. Item 58 assumes each of Q1-Q3 paid its tax payable, so item 65
    matches the 4th quarter's tax payable.
    """
    item_47 = sum((q.total for q in quarters), Decimal(0))
    item_48 = Decimal(0)
    item_49 = to_peso(item_47 - item_48)
    item_52 = Decimal(0)  # non-operating income isn't tracked
    item_53 = item_49 + to_peso(item_52)
    item_54 = EXEMPTION
    item_55 = item_53 - item_54
    item_56 = to_peso(max(item_55, Decimal(0)) * TAX_RATE)

    item_57 = Decimal(0)
    item_58 = sum(q.tax_payable for q in quarters[:3])
    item_59 = Decimal(0)  # 2307s aren't tracked yet
    item_60 = Decimal(0)
    item_61 = Decimal(0)
    item_62 = Decimal(0)
    item_63 = Decimal(0)
    item_64 = item_57 + item_58 + item_59 + item_60 + item_61 + item_62 + item_63

    return Form1701AItems(
        item_47=item_47,
        item_48=item_48,
        item_49=item_49,
        item_52=item_52,
        item_53=item_53,
        item_54=item_54,
        item_55=item_55,
        item_56=item_56,
        item_57=item_57,
        item_58=item_58,
        item_59=item_59,
        item_60=item_60,
        item_61=item_61,
        item_62=item_62,
        item_63=item_63,
        item_64=item_64,
        item_65=item_56 - item_64,
    )
