"""Pure financial-mathematics functions using Decimal arithmetic."""

from dataclasses import dataclass
from decimal import Decimal, DecimalException, localcontext

from .validation import NumericInput, non_negative_decimal, positive_integer

RANGE_ERROR = "The requested calculation exceeds the supported range."


@dataclass(frozen=True)
class InterestResult:
    """Interest earned and the resulting final amount."""

    interest: Decimal
    final_amount: Decimal


def simple_interest(
    principal: NumericInput, annual_rate: NumericInput, years: NumericInput
) -> InterestResult:
    """Calculate simple interest; ``annual_rate`` is a percentage, not a fraction."""
    amount = non_negative_decimal(principal, "Principal")
    rate = non_negative_decimal(annual_rate, "Annual rate")
    duration = non_negative_decimal(years, "Duration")

    try:
        with localcontext() as context:
            context.prec = 28
            interest = amount * rate * duration / Decimal("100")
            final_amount = amount + interest
            if not interest.is_finite() or not final_amount.is_finite():
                raise ValueError(RANGE_ERROR)
    except DecimalException as exc:
        raise ValueError(RANGE_ERROR) from exc

    return InterestResult(interest=interest, final_amount=final_amount)


def compound_interest(
    principal: NumericInput,
    annual_rate: NumericInput,
    years: NumericInput,
    frequency: NumericInput = 1,
) -> InterestResult:
    """Calculate compound interest with a positive integer frequency per year."""
    amount = non_negative_decimal(principal, "Principal")
    rate = non_negative_decimal(annual_rate, "Annual rate")
    duration = non_negative_decimal(years, "Duration")
    periods_per_year = positive_integer(frequency, "Compounding frequency")

    try:
        with localcontext() as context:
            context.prec = 28
            periods = Decimal(periods_per_year)
            periodic_rate = rate / (Decimal("100") * periods)
            exponent = periods * duration
            final_amount = amount * (Decimal("1") + periodic_rate) ** exponent
            interest = final_amount - amount
            if not interest.is_finite() or not final_amount.is_finite():
                raise ValueError(RANGE_ERROR)
    except DecimalException as exc:
        raise ValueError(RANGE_ERROR) from exc

    return InterestResult(interest=interest, final_amount=final_amount)
