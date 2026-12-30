from decimal import Decimal

import pytest

from interest_calculator.calculations import calculate_simple_interest
from interest_calculator.validation import parse_non_negative_decimal


@pytest.mark.parametrize("value", ["", "abc", "NaN", "Infinity", "-Infinity"])
def test_invalid_decimal_values_are_rejected(value: str) -> None:
    with pytest.raises(ValueError):
        parse_non_negative_decimal(value, "principal")


@pytest.mark.parametrize("value", ["-1", Decimal("-0.01")])
def test_negative_values_are_rejected(value: str | Decimal) -> None:
    with pytest.raises(ValueError, match="greater than or equal to zero"):
        calculate_simple_interest(value, "5", "2")


@pytest.mark.parametrize("value", [1.25, True])
def test_float_and_boolean_values_are_rejected(value: float | bool) -> None:
    with pytest.raises(ValueError, match="decimal string, integer, or Decimal"):
        calculate_simple_interest(value, "5", "2")


def test_decimal_input_is_supported() -> None:
    result = calculate_simple_interest(Decimal("100"), Decimal("5"), Decimal("1"))

    assert result.interest_earned == Decimal("5")
