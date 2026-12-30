from decimal import Decimal

import pytest

from interest_calculator.validation import non_negative_decimal, positive_integer


@pytest.mark.parametrize("value", ["NaN", "Infinity", "-Infinity", "abc", ""])
def test_non_finite_or_non_numeric_values_are_rejected(value: str) -> None:
    with pytest.raises(ValueError):
        non_negative_decimal(value, "Amount")


def test_boolean_is_not_accepted_as_a_number() -> None:
    with pytest.raises(ValueError):
        non_negative_decimal(True, "Amount")


def test_positive_integer_accepts_integral_decimal_string() -> None:
    assert positive_integer("12.0", "Frequency") == 12


def test_positive_integer_rejects_fraction() -> None:
    with pytest.raises(ValueError, match="positive integer"):
        positive_integer(Decimal("12.5"), "Frequency")
