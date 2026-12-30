"""Compatibility entry point for the original IBM compound-interest example.

Original example author: Upkar Lidder (IBM).
Adapted in this repository in 2026; see ATTRIBUTION.md and LICENSE.
"""

import sys

from interest_calculator.calculations import calculate_compound_interest
from interest_calculator.formatting import format_amount


def compound_interest(p: float, t: float, r: float) -> float:
    """Return the final amount, preserving the original function's semantics."""
    result = calculate_compound_interest(str(p), str(r), str(t), frequency=1)
    return float(result.final_amount)


if __name__ == "__main__":
    principal = input("Enter the principal amount: ")
    years = input("Enter the time period in years: ")
    annual_rate = input("Enter the annual rate of interest (%): ")

    try:
        result = calculate_compound_interest(
            principal,
            annual_rate,
            years,
            frequency=1,
        )
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc

    print(f"Interest earned: {format_amount(result.interest_earned)}")
    print(f"Final amount: {format_amount(result.final_amount)}")
