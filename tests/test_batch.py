import csv
from decimal import Decimal

import pytest

from interest_calculator.batch import calculate_csv


def test_batch_calculates_simple_and_compound_rows(tmp_path) -> None:
    input_path = tmp_path / "scenarios.csv"
    output_path = tmp_path / "results.csv"
    input_path.write_text(
        "calculation,principal,rate,years,frequency\n"
        "simple,1000,5,2,\n"
        "compound,1000,5,2,12\n",
        encoding="utf-8",
    )

    assert calculate_csv(input_path, output_path) == 2

    with output_path.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    assert rows[0]["calculation"] == "simple"
    assert Decimal(rows[0]["interest"]) == Decimal("100")
    assert Decimal(rows[0]["final_amount"]) == Decimal("1100")
    assert rows[0]["frequency"] == ""
    assert rows[1]["calculation"] == "compound"
    assert Decimal(rows[1]["interest"]) > Decimal("104")
    assert Decimal(rows[1]["final_amount"]) > Decimal("1104")
    assert rows[1]["frequency"] == "12"


def test_batch_defaults_compound_frequency_to_annual_when_column_is_absent(
    tmp_path,
) -> None:
    input_path = tmp_path / "scenarios.csv"
    output_path = tmp_path / "results.csv"
    input_path.write_text(
        "calculation,principal,rate,years\ncompound,1000,5,2\n",
        encoding="utf-8",
    )

    assert calculate_csv(input_path, output_path) == 1
    with output_path.open(encoding="utf-8", newline="") as file:
        row = next(csv.DictReader(file))

    assert row["frequency"] == "1"
    assert Decimal(row["final_amount"]) == Decimal("1102.5000")


def test_batch_reports_invalid_row_number_without_writing_partial_output(
    tmp_path,
) -> None:
    input_path = tmp_path / "scenarios.csv"
    output_path = tmp_path / "results.csv"
    input_path.write_text(
        "calculation,principal,rate,years\nsimple,1000,not-a-rate,2\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Row 2"):
        calculate_csv(input_path, output_path)

    assert not output_path.exists()


def test_batch_rejects_missing_required_columns(tmp_path) -> None:
    input_path = tmp_path / "scenarios.csv"
    output_path = tmp_path / "results.csv"
    input_path.write_text(
        "calculation,principal,rate\nsimple,1000,5\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="years"):
        calculate_csv(input_path, output_path)


def test_batch_rejects_same_input_and_output_path(tmp_path) -> None:
    input_path = tmp_path / "scenarios.csv"
    input_path.write_text(
        "calculation,principal,rate,years\nsimple,1000,5,2\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="must be different"):
        calculate_csv(input_path, input_path)


def test_batch_rejects_empty_file_without_header(tmp_path) -> None:
    input_path = tmp_path / "scenarios.csv"
    output_path = tmp_path / "results.csv"
    input_path.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="header row"):
        calculate_csv(input_path, output_path)


def test_batch_rejects_duplicate_header_names(tmp_path) -> None:
    input_path = tmp_path / "scenarios.csv"
    output_path = tmp_path / "results.csv"
    input_path.write_text(
        "calculation,principal,rate,years,rate\nsimple,1000,5,2,5\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="duplicate"):
        calculate_csv(input_path, output_path)


def test_batch_reports_missing_value_in_source_row(tmp_path) -> None:
    input_path = tmp_path / "scenarios.csv"
    output_path = tmp_path / "results.csv"
    input_path.write_text(
        "calculation,principal,rate,years\nsimple,1000,5\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Row 2.*years"):
        calculate_csv(input_path, output_path)


def test_batch_rejects_extra_values_in_a_row(tmp_path) -> None:
    input_path = tmp_path / "scenarios.csv"
    output_path = tmp_path / "results.csv"
    input_path.write_text(
        "calculation,principal,rate,years\nsimple,1000,5,2,unexpected\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Row 2.*more values"):
        calculate_csv(input_path, output_path)


def test_batch_rejects_unknown_calculation_type(tmp_path) -> None:
    input_path = tmp_path / "scenarios.csv"
    output_path = tmp_path / "results.csv"
    input_path.write_text(
        "calculation,principal,rate,years\nunsupported,1000,5,2\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="calculation.*simple.*compound"):
        calculate_csv(input_path, output_path)


def test_batch_skips_blank_rows_but_requires_at_least_one_scenario(tmp_path) -> None:
    input_path = tmp_path / "scenarios.csv"
    output_path = tmp_path / "results.csv"
    input_path.write_text(
        "calculation,principal,rate,years\n,,,,\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="at least one data row"):
        calculate_csv(input_path, output_path)


def test_batch_reports_missing_input_file(tmp_path) -> None:
    input_path = tmp_path / "missing.csv"
    output_path = tmp_path / "results.csv"

    with pytest.raises(ValueError, match="CSV processing failed"):
        calculate_csv(input_path, output_path)
