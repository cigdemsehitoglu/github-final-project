"""Command-line interface for the Interest Calculator."""

import argparse
import sys
from collections.abc import Sequence
from decimal import ROUND_HALF_UP, Decimal, DecimalException, localcontext

from .calculations import (
    InterestResult,
    compound_interest,
    effective_annual_rate,
    simple_interest,
)


def _format_money(value: Decimal) -> str:
    """Format a Decimal amount to two places using half-up rounding."""
    try:
        with localcontext() as context:
            context.prec = max(28, len(value.as_tuple().digits) + 4)
            rounded = value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    except DecimalException as exc:
        raise ValueError("The result is too large to display.") from exc
    return format(rounded, "f")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="interest-calculator",
        description="Calculate simple or compound interest.",
    )
    subparsers = parser.add_subparsers(dest="calculation", required=True)

    for name in ("simple", "compound"):
        command = subparsers.add_parser(name, help=f"Calculate {name} interest.")
        command.add_argument(
            "--principal", required=True, help="Initial amount (>= 0)."
        )
        command.add_argument(
            "--rate", required=True, help="Annual interest rate in percent (>= 0)."
        )
        command.add_argument("--years", required=True, help="Duration in years (>= 0).")
        if name == "compound":
            command.add_argument(
                "--frequency",
                default="1",
                help="Compounding periods per year (positive integer; default: 1).",
            )

    effective = subparsers.add_parser(
        "effective-rate",
        help="Convert a nominal annual rate to an effective annual rate.",
    )
    effective.add_argument(
        "--rate", required=True, help="Nominal annual interest rate in percent (>= 0)."
    )
    effective.add_argument(
        "--frequency",
        default="1",
        help="Compounding periods per year (positive integer; default: 1).",
    )
    return parser


def _display_result(result: InterestResult) -> None:
    print(f"Interest earned: {_format_money(result.interest)}")
    print(f"Final amount: {_format_money(result.final_amount)}")


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line application and return a process exit code."""
    args = _build_parser().parse_args(argv)
    try:
        if args.calculation == "simple":
            result = simple_interest(args.principal, args.rate, args.years)
            _display_result(result)
        elif args.calculation == "compound":
            result = compound_interest(
                args.principal, args.rate, args.years, args.frequency
            )
            _display_result(result)
        else:
            result = effective_annual_rate(args.rate, args.frequency)
            print(f"Effective annual rate: {_format_money(result)}%")
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    return 0
