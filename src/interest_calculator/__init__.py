"""Interest Calculator package."""

from .calculations import (
    InterestResult,
    compound_interest,
    effective_annual_rate,
    simple_interest,
)

__all__ = [
    "InterestResult",
    "compound_interest",
    "effective_annual_rate",
    "simple_interest",
]
