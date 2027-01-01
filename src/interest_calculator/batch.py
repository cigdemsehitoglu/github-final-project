"""CSV batch processing for simple and compound interest scenarios."""

import csv
from pathlib import Path

from .calculations import compound_interest, simple_interest

REQUIRED_COLUMNS = {"calculation", "principal", "rate", "years"}
OUTPUT_COLUMNS = [
    "calculation",
    "principal",
    "rate",
    "years",
    "frequency",
    "interest",
    "final_amount",
]


def calculate_csv(input_path: str | Path, output_path: str | Path) -> int:
    """Calculate all scenarios in an input CSV and write a results CSV.

    Required input columns are calculation, principal, rate, and years.
    The optional frequency column defaults to annual compounding for compound
    rows. Results preserve Decimal precision instead of display rounding.
    """
    source = Path(input_path)
    target = Path(output_path)
    if source.resolve() == target.resolve():
        raise ValueError("Input and output paths must be different.")

    results: list[dict[str, str]] = []
    try:
        with source.open("r", encoding="utf-8-sig", newline="") as input_file:
            reader = csv.DictReader(input_file)
            if reader.fieldnames is None:
                raise ValueError("Input CSV must include a header row.")

            headers = [(name or "").strip().lower() for name in reader.fieldnames]
            if len(headers) != len(set(headers)):
                raise ValueError("Input CSV contains duplicate column names.")
            reader.fieldnames = headers
            missing = sorted(REQUIRED_COLUMNS - set(headers))
            if missing:
                raise ValueError(
                    "Input CSV is missing required columns: " + ", ".join(missing)
                )

            for line_number, row in enumerate(reader, start=2):
                extra_values = row.get(None) or []
                if any((value or "").strip() for value in extra_values):
                    raise ValueError(
                        f"Row {line_number}: contains more values than the header."
                    )
                if not any(
                    (value or "").strip()
                    for key, value in row.items()
                    if key is not None
                ):
                    continue

                for column in REQUIRED_COLUMNS:
                    value = row.get(column)
                    if value is None or not value.strip():
                        raise ValueError(f"Row {line_number}: '{column}' is required.")

                calculation = row["calculation"].strip().lower()
                principal = row["principal"].strip()
                rate = row["rate"].strip()
                years = row["years"].strip()

                try:
                    if calculation == "simple":
                        result = simple_interest(principal, rate, years)
                        frequency = ""
                    elif calculation == "compound":
                        frequency = (row.get("frequency") or "").strip() or "1"
                        result = compound_interest(principal, rate, years, frequency)
                    else:
                        raise ValueError(
                            "'calculation' must be either 'simple' or 'compound'."
                        )
                except ValueError as exc:
                    raise ValueError(f"Row {line_number}: {exc}") from exc

                results.append(
                    {
                        "calculation": calculation,
                        "principal": principal,
                        "rate": rate,
                        "years": years,
                        "frequency": frequency,
                        "interest": format(result.interest, "f"),
                        "final_amount": format(result.final_amount, "f"),
                    }
                )

        if not results:
            raise ValueError("Input CSV must contain at least one data row.")

        with target.open("w", encoding="utf-8", newline="") as output_file:
            writer = csv.DictWriter(output_file, fieldnames=OUTPUT_COLUMNS)
            writer.writeheader()
            writer.writerows(results)
    except (OSError, csv.Error) as exc:
        raise ValueError(f"CSV processing failed: {exc}") from exc

    return len(results)
