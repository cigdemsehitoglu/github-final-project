"""Input validation for financial calculation parameters."""

from decimal import Decimal, InvalidOperation

DecimalInput = Decimal | int | str


def parse_non_negative_decimal(value: DecimalInput, field_name: str) -> Decimal:
    """Convert a supported input to a finite, non-negative Decimal.

    Float inputs are rejected because their binary representation can introduce
    surprises into decimal calculations. Callers should pass strings, integers,
    or Decimal instances instead.
    """
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(
            f"{field_name} must be a decimal string, integer, or Decimal value."
        )

    try:
        parsed = value if isinstance(value, Decimal) else Decimal(str(value).strip())
    except (InvalidOperation, TypeError, ValueError) as exc:
        raise ValueError(f"{field_name} must be a valid decimal number.") from exc

    if not parsed.is_finite():
        raise ValueError(f"{field_name} must be finite.")

    if parsed < 0:
        raise ValueError(f"{field_name} must be greater than or equal to zero.")

    return parsed


def validate_frequency(frequency: int) -> int:
    """Return a valid positive integer compounding frequency."""
    if isinstance(frequency, bool) or not isinstance(frequency, int):
        raise ValueError("frequency must be a positive integer.")

    if frequency <= 0:
        raise ValueError("frequency must be a positive integer.")

    return frequency
