"""Presentation helpers for monetary values."""

from decimal import ROUND_HALF_UP, Decimal, localcontext

CENT = Decimal("0.01")


def format_amount(value: Decimal) -> str:
    """Format a Decimal with grouping and two decimals using ROUND_HALF_UP."""
    with localcontext() as context:
        required_precision = max(
            28,
            value.adjusted() + 5,
            len(value.as_tuple().digits) + 5,
        )
        context.prec = required_precision
        rounded = value.quantize(CENT, rounding=ROUND_HALF_UP)

    return f"{rounded:,.2f}"
