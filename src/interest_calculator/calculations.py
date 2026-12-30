"""Simple and compound interest calculations using Decimal arithmetic."""

from dataclasses import dataclass
from decimal import Decimal, DecimalException, localcontext

from .validation import DecimalInput, parse_non_negative_decimal, validate_frequency

HUNDRED = Decimal("100")
ONE = Decimal("1")


@dataclass(frozen=True, slots=True)
class InterestResult:
    """Unrounded calculation result; formatting and rounding happen at display time."""

    principal: Decimal
    interest_earned: Decimal
    final_amount: Decimal


def calculate_simple_interest(
    principal: DecimalInput,
    annual_rate_percent: DecimalInput,
    years: DecimalInput,
) -> InterestResult:
    """Calculate simple interest and final amount.

    All inputs are non-negative. The returned values retain Decimal precision;
    callers should round only when presenting monetary values.
    """
    amount = parse_non_negative_decimal(principal, "principal")
    rate = parse_non_negative_decimal(annual_rate_percent, "annual_rate_percent")
    duration = parse_non_negative_decimal(years, "years")

    try:
        with localcontext() as context:
            context.prec = 28
            earned = amount * rate * duration / HUNDRED
            final_amount = amount + earned
    except DecimalException as exc:
        raise ValueError(
            "The supplied values exceed the supported numeric range."
        ) from exc

    if not earned.is_finite() or not final_amount.is_finite():
        raise ValueError("The supplied values exceed the supported numeric range.")

    return InterestResult(
        principal=amount,
        interest_earned=earned,
        final_amount=final_amount,
    )


def calculate_compound_interest(
    principal: DecimalInput,
    annual_rate_percent: DecimalInput,
    years: DecimalInput,
    frequency: int = 1,
) -> InterestResult:
    """Calculate compound interest with a positive periods-per-year frequency.

    The number of periods is frequency multiplied by the duration in years.
    Decimal arithmetic is used throughout; no currency-specific rounding is
    applied until the result is formatted for display.
    """
    amount = parse_non_negative_decimal(principal, "principal")
    rate = parse_non_negative_decimal(annual_rate_percent, "annual_rate_percent")
    duration = parse_non_negative_decimal(years, "years")
    periods_per_year = validate_frequency(frequency)

    try:
        with localcontext() as context:
            context.prec = 28
            frequency_decimal = Decimal(periods_per_year)
            period_rate = rate / (HUNDRED * frequency_decimal)
            growth_factor = ONE + period_rate
            total_periods = frequency_decimal * duration
            final_amount = amount * (growth_factor**total_periods)
            earned = final_amount - amount
    except (DecimalException, OverflowError) as exc:
        raise ValueError(
            "The supplied values exceed the supported numeric range."
        ) from exc

    if not earned.is_finite() or not final_amount.is_finite():
        raise ValueError("The supplied values exceed the supported numeric range.")

    return InterestResult(
        principal=amount,
        interest_earned=earned,
        final_amount=final_amount,
    )
