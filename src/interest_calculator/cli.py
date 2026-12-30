"""Command-line interface for Interest Calculator."""

import argparse
from collections.abc import Sequence

from .calculations import calculate_compound_interest, calculate_simple_interest
from .formatting import format_amount


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(
        prog="interest-calculator",
        description="Calculate simple or compound interest.",
    )
    subparsers = parser.add_subparsers(dest="calculation", required=True)

    simple_parser = subparsers.add_parser("simple", help="Calculate simple interest.")
    compound_parser = subparsers.add_parser(
        "compound",
        help="Calculate compound interest.",
    )

    for command_parser in (simple_parser, compound_parser):
        command_parser.add_argument(
            "--principal",
            required=True,
            help="Principal amount.",
        )
        command_parser.add_argument(
            "--rate",
            required=True,
            help="Annual interest rate as a percentage.",
        )
        command_parser.add_argument(
            "--years",
            required=True,
            help="Duration in years.",
        )

    compound_parser.add_argument(
        "--frequency",
        type=int,
        default=1,
        help="Compounding periods per year (default: 1).",
    )

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return a process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.calculation == "simple":
            result = calculate_simple_interest(args.principal, args.rate, args.years)
        else:
            result = calculate_compound_interest(
                args.principal,
                args.rate,
                args.years,
                args.frequency,
            )
    except ValueError as exc:
        parser.error(str(exc))

    print(f"Calculation: {args.calculation}")
    print(f"Principal: {format_amount(result.principal)}")
    print(f"Interest earned: {format_amount(result.interest_earned)}")
    print(f"Final amount: {format_amount(result.final_amount)}")
    return 0
