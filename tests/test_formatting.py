from decimal import Decimal

import pytest

from interest_calculator.formatting import format_amount


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (Decimal("2.344"), "2.34"),
        (Decimal("2.345"), "2.35"),
        (Decimal("1234.5"), "1,234.50"),
    ],
)
def test_format_amount_uses_two_decimals_and_half_up_rounding(
    value: Decimal,
    expected: str,
) -> None:
    assert format_amount(value) == expected
