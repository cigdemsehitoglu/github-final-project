"""Interest Calculator public Python API."""

from .calculations import (
    InterestResult,
    calculate_compound_interest,
    calculate_simple_interest,
)

__all__ = [
    "InterestResult",
    "calculate_compound_interest",
    "calculate_simple_interest",
]

__version__ = "0.1.0"
