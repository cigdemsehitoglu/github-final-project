from decimal import Decimal

import pytest

from interest_calculator import (
    compound_interest,
    effective_annual_rate,
    simple_interest,
)


def test_simple_interest_known_example() -> None:
    result = simple_interest("1000", "5", "2")
    assert result.interest == Decimal("100")
    assert result.final_amount == Decimal("1100")


def test_compound_interest_annual_known_example() -> None:
    result = compound_interest("1000", "5", "2", 1)
    assert result.interest == Decimal("102.5000")
    assert result.final_amount == Decimal("1102.5000")


def test_compound_interest_monthly_known_example() -> None:
    result = compound_interest("1000", "5", "2", 12)
    assert result.interest.quantize(Decimal("0.01")) == Decimal("104.94")
    assert result.final_amount.quantize(Decimal("0.01")) == Decimal("1104.94")


@pytest.mark.parametrize(
    ("function", "args"),
    [
        (simple_interest, ("1000", "0", "2")),
        (simple_interest, ("1000", "5", "0")),
        (simple_interest, ("0", "5", "2")),
        (compound_interest, ("1000", "0", "2", 12)),
        (compound_interest, ("1000", "5", "0", 12)),
        (compound_interest, ("0", "5", "2", 12)),
    ],
)
def test_zero_cases_return_zero_interest(function, args) -> None:
    result = function(*args)
    assert result.interest == 0


def test_decimal_principal_is_preserved() -> None:
    result = simple_interest("1250.50", "5", "2")
    assert result.interest == Decimal("125.05")
    assert result.final_amount == Decimal("1375.55")


def test_fractional_duration_is_supported() -> None:
    result = compound_interest("1000", "5", "0.5", 12)
    assert result.final_amount > Decimal("1000")


@pytest.mark.parametrize(
    "args",
    [
        ("-1", "5", "2"),
        ("1000", "-5", "2"),
        ("1000", "5", "-2"),
        ("abc", "5", "2"),
        ("", "5", "2"),
        ("NaN", "5", "2"),
        ("Infinity", "5", "2"),
    ],
)
def test_invalid_simple_interest_inputs_raise_value_error(args) -> None:
    with pytest.raises(ValueError):
        simple_interest(*args)


@pytest.mark.parametrize("frequency", [0, -1, "0", "-12", "1.5", "NaN", "abc"])
def test_invalid_compounding_frequency_raises_value_error(frequency) -> None:
    with pytest.raises(ValueError, match="positive integer"):
        compound_interest("1000", "5", "2", frequency)


def test_effective_annual_rate_monthly_example() -> None:
    result = effective_annual_rate("12", 12)
    assert result.quantize(Decimal("0.000001")) == Decimal("12.682503")


def test_effective_annual_rate_annual_frequency_matches_nominal_rate() -> None:
    assert effective_annual_rate("7.25", 1) == Decimal("7.25")


def test_effective_annual_rate_zero_nominal_rate_is_zero() -> None:
    assert effective_annual_rate("0", 12) == Decimal("0")


@pytest.mark.parametrize("frequency", [0, -1, "1.5", "NaN", "abc"])
def test_effective_annual_rate_rejects_invalid_frequency(frequency) -> None:
    with pytest.raises(ValueError, match="positive integer"):
        effective_annual_rate("5", frequency)


@pytest.mark.parametrize("rate", ["-1", "NaN", "Infinity", "abc"])
def test_effective_annual_rate_rejects_invalid_rate(rate) -> None:
    with pytest.raises(ValueError):
        effective_annual_rate(rate, 12)
