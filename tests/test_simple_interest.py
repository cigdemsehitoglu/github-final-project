from decimal import Decimal

import pytest

from interest_calculator.calculations import calculate_simple_interest


def test_simple_interest_known_result() -> None:
    result = calculate_simple_interest("1000", "5", "2")

    assert result.interest_earned == Decimal("100")
    assert result.final_amount == Decimal("1100")


def test_simple_interest_decimal_principal() -> None:
    result = calculate_simple_interest("1250.50", "5", "2")

    assert result.interest_earned == Decimal("125.05")
    assert result.final_amount == Decimal("1375.55")


@pytest.mark.parametrize(
    ("principal", "rate", "years"),
    [
        ("0", "5", "2"),
        ("1000", "0", "2"),
        ("1000", "5", "0"),
    ],
)
def test_simple_interest_zero_boundaries(
    principal: str,
    rate: str,
    years: str,
) -> None:
    result = calculate_simple_interest(principal, rate, years)

    assert result.interest_earned == Decimal("0")
    assert result.final_amount == Decimal(principal)
