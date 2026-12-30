"""Input validation for interest calculations."""

from decimal import Decimal, InvalidOperation

NumericInput = Decimal | str | int | float


def non_negative_decimal(value: NumericInput, field_name: str) -> Decimal:
    """Convert a numeric input to a finite, non-negative Decimal."""
    if isinstance(value, bool):
        raise ValueError(f"{field_name} must be a valid number.")

    try:
        result = value if isinstance(value, Decimal) else Decimal(str(value).strip())
    except (InvalidOperation, TypeError, ValueError) as exc:
        raise ValueError(f"{field_name} must be a valid number.") from exc

    if not result.is_finite():
        raise ValueError(f"{field_name} must be finite.")
    if result < 0:
        raise ValueError(f"{field_name} must be zero or greater.")
    return result


def positive_integer(value: NumericInput, field_name: str) -> int:
    """Convert a value to a positive integer, rejecting fractions and booleans."""
    if isinstance(value, bool):
        raise ValueError(f"{field_name} must be a positive integer.")

    try:
        number = value if isinstance(value, Decimal) else Decimal(str(value).strip())
    except (InvalidOperation, TypeError, ValueError) as exc:
        raise ValueError(f"{field_name} must be a positive integer.") from exc

    if not number.is_finite() or number <= 0 or number != number.to_integral_value():
        raise ValueError(f"{field_name} must be a positive integer.")
    return int(number)
