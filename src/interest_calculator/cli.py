"""Command-line interface for the Interest Calculator."""

import argparse
import json
import sys
from collections.abc import Sequence
from decimal import ROUND_HALF_UP, Decimal, DecimalException, localcontext

from .batch import calculate_csv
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


def _add_output_format_argument(command: argparse.ArgumentParser) -> None:
    command.add_argument(
        "--format",
        dest="output_format",
        choices=("text", "json"),
        default="text",
        help="Output format: human-readable text or machine-readable JSON.",
    )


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
        _add_output_format_argument(command)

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
    _add_output_format_argument(effective)

    batch = subparsers.add_parser(
        "batch",
        help="Calculate multiple simple or compound scenarios from a CSV file.",
    )
    batch.add_argument(
        "--input", required=True, help="Path to the input scenarios CSV."
    )
    batch.add_argument("--output", required=True, help="Path for the results CSV.")
    return parser


def _display_result(
    result: InterestResult, calculation: str, output_format: str
) -> None:
    """Print a calculation result as text or stable JSON with decimal strings."""
    interest = _format_money(result.interest)
    final_amount = _format_money(result.final_amount)
    if output_format == "json":
        print(
            json.dumps(
                {
                    "calculation": calculation,
                    "final_amount": final_amount,
                    "interest": interest,
                },
                sort_keys=True,
            )
        )
        return

    print(f"Interest earned: {interest}")
    print(f"Final amount: {final_amount}")


def _display_effective_rate(rate: Decimal, output_format: str) -> None:
    """Print an effective annual rate as text or stable JSON."""
    formatted_rate = _format_money(rate)
    if output_format == "json":
        print(
            json.dumps(
                {
                    "calculation": "effective-rate",
                    "effective_annual_rate": formatted_rate,
                    "unit": "percent",
                },
                sort_keys=True,
            )
        )
        return

    print(f"Effective annual rate: {formatted_rate}%")


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line application and return a process exit code."""
    args = _build_parser().parse_args(argv)
    try:
        if args.calculation == "batch":
            count = calculate_csv(args.input, args.output)
            print(f"Processed {count} row(s). Results: {args.output}")
        elif args.calculation == "simple":
            result = simple_interest(args.principal, args.rate, args.years)
            _display_result(result, "simple", args.output_format)
        elif args.calculation == "compound":
            result = compound_interest(
                args.principal, args.rate, args.years, args.frequency
            )
            _display_result(result, "compound", args.output_format)
        else:
            result = effective_annual_rate(args.rate, args.frequency)
            _display_effective_rate(result, args.output_format)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    return 0
