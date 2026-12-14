from datetime import date
from decimal import Decimal

import pytest
from pydantic import ValidationError

from apps.books_of_accounts.utils.tax import compute_quarterly_tax, quarterly_tax, to_peso
from apps.businesses.tests.factories import IncomeFactory

# Quarterly income for 2026, with expected results checked against the returns actually filed.
FILED_2026 = {1: Decimal("226768.00"), 2: Decimal("249538.92"), 3: Decimal("178043.04")}


def quarter_figures(q):
    """(income, cumulative, taxable, tax_payable) of a quarter, for compact assertions."""
    return (q.income, q.cumulative, q.taxable, q.tax_payable)


def test_to_peso_rounds_half_up_like_ebirforms():
    """Amounts round to whole pesos half up (.50 goes up), matching eBIRForms."""
    assert to_peso(Decimal("100000.50")) == 100001
    assert to_peso(Decimal("100000.49")) == 100000
    assert to_peso(Decimal("18104.56")) == 18105
    assert to_peso(Decimal("2.5")) == 3  # Python's round() would give 2


def test_compute_quarterly_tax_filed_2026():
    """Real 2026 quarterly income gives the same figures as the filed 1701Q returns."""
    q1, q2, q3, q4 = compute_quarterly_tax(FILED_2026)

    assert quarter_figures(q1) == (226768, 226768, 0, 0)
    assert quarter_figures(q2) == (249539, 476307, 226307, 18105)
    assert quarter_figures(q3) == (178043, 654350, 404350, 14243)
    assert quarter_figures(q4) == (0, 654350, 404350, 0)


def test_compute_quarterly_tax_no_tax_below_exemption():
    """No tax is payable while cumulative income stays under the ₱250,000 exemption."""
    quarters = compute_quarterly_tax({1: Decimal("100000"), 2: Decimal("100000"), 3: Decimal("49999")})

    assert [q.tax_payable for q in quarters] == [0, 0, 0, 0]
    assert quarters[2].cumulative == 249999


def test_compute_quarterly_tax_starts_in_quarter_that_crosses_exemption():
    """Tax applies only to the amount above ₱250,000, from the quarter that crosses it."""
    q1, q2, _, _ = compute_quarterly_tax({1: Decimal("200000"), 2: Decimal("100000")})

    assert q1.tax_payable == 0
    assert q2.taxable == 50000
    assert q2.tax_payable == 4000  # 50,000 x 8%


def test_compute_quarterly_tax_payable_sums_to_tax_on_full_year():
    """Quarterly payments add up to 8% of the full year's income above the exemption."""
    quarters = compute_quarterly_tax({1: Decimal("300000"), 2: Decimal("250000"), 3: Decimal("125000")})

    full_year_tax = to_peso((quarters[-1].cumulative - 250000) * Decimal("0.08"))
    assert sum(q.tax_payable for q in quarters) == full_year_tax


def test_compute_quarterly_tax_missing_quarters_count_as_zero():
    """Quarters with no income are zero, not errors."""
    quarters = compute_quarterly_tax({})

    assert [(q.total, q.cumulative, q.tax_payable) for q in quarters] == [(0, 0, 0)] * 4


def test_compute_quarterly_tax_rejects_negative_income():
    """Negative income is invalid input."""
    with pytest.raises(ValidationError):
        compute_quarterly_tax({1: Decimal("-1.00")})


def test_compute_quarterly_tax_rejects_quarter_outside_1_to_4():
    """Only quarters 1 to 4 are accepted."""
    with pytest.raises(ValidationError):
        compute_quarterly_tax({5: Decimal("1000.00")})


def test_compute_quarterly_tax_results_are_read_only():
    """Computed figures can't be changed after the fact."""
    q1 = compute_quarterly_tax(FILED_2026)[0]

    with pytest.raises(ValidationError):
        q1.tax_payable = 0  # ty: ignore[invalid-assignment]  (asserting the model is frozen)


def test_quarterly_tax_sums_income_per_quarter_for_that_user_and_year(db, user, other_user):
    """Income is totalled per quarter by date received, ignoring other years and other users."""
    IncomeFactory.create(user=user, date=date(2026, 2, 1), amount=Decimal("100000.00"))
    IncomeFactory.create(user=user, date=date(2026, 3, 31), amount=Decimal("126768.00"))  # still Q1
    IncomeFactory.create(user=user, date=date(2026, 4, 1), amount=Decimal("249538.92"))  # Q2
    IncomeFactory.create(user=user, date=date(2025, 12, 31), amount=Decimal("999999.00"))  # other year
    IncomeFactory.create(user=other_user, date=date(2026, 2, 1), amount=Decimal("888888.00"))

    quarters = quarterly_tax(user, 2026)

    assert [q.total for q in quarters] == [Decimal("226768.00"), Decimal("249538.92"), 0, 0]
    assert quarters[1].tax_payable == 18105
