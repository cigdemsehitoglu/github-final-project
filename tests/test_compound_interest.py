from decimal import Decimal

import pytest

from interest_calculator.calculations import calculate_compound_interest


def test_annual_compounding_known_result() -> None:
    result = calculate_compound_interest("1000", "5", "2", frequency=1)

    assert result.interest_earned == Decimal("102.50")
    assert result.final_amount == Decimal("1102.50")


def test_monthly_compounding_known_result() -> None:
    result = calculate_compound_interest("1000", "5", "2", frequency=12)

    assert result.interest_earned.quantize(Decimal("0.01")) == Decimal("104.94")
    assert result.final_amount.quantize(Decimal("0.01")) == Decimal("1104.94")


def test_zero_rate_produces_no_interest() -> None:
    result = calculate_compound_interest("1000", "0", "2", frequency=12)

    assert result.interest_earned == Decimal("0")
    assert result.final_amount == Decimal("1000")


@pytest.mark.parametrize("frequency", [0, -12, 1.5, True])
def test_compounding_frequency_must_be_positive_integer(frequency: int) -> None:
    with pytest.raises(ValueError, match="positive integer"):
        calculate_compound_interest("1000", "5", "2", frequency=frequency)
