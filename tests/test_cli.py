import csv
import json

from interest_calculator.cli import main


def test_simple_cli_displays_interest_and_final_amount(capsys) -> None:
    assert main(["simple", "--principal", "1000", "--rate", "5", "--years", "2"]) == 0
    output = capsys.readouterr().out
    assert "Interest earned: 100.00" in output
    assert "Final amount: 1100.00" in output


def test_compound_cli_supports_monthly_compounding(capsys) -> None:
    assert (
        main(
            [
                "compound",
                "--principal",
                "1000",
                "--rate",
                "5",
                "--years",
                "2",
                "--frequency",
                "12",
            ]
        )
        == 0
    )
    output = capsys.readouterr().out
    assert "Interest earned: 104.94" in output
    assert "Final amount: 1104.94" in output


def test_cli_reports_invalid_values_without_traceback(capsys) -> None:
    assert main(["simple", "--principal", "-1", "--rate", "5", "--years", "2"]) == 2
    captured = capsys.readouterr()
    assert "Error:" in captured.err
    assert "Traceback" not in captured.err


def test_cli_uses_half_up_rounding_for_money(capsys) -> None:
    assert main(["simple", "--principal", "1", "--rate", "0.5", "--years", "1"]) == 0
    output = capsys.readouterr().out
    assert "Interest earned: 0.01" in output
    assert "Final amount: 1.01" in output


def test_effective_rate_cli_displays_percentage(capsys) -> None:
    assert main(["effective-rate", "--rate", "12", "--frequency", "12"]) == 0
    assert "Effective annual rate: 12.68%" in capsys.readouterr().out


def test_effective_rate_cli_rejects_invalid_frequency(capsys) -> None:
    assert main(["effective-rate", "--rate", "12", "--frequency", "1.5"]) == 2
    assert "positive integer" in capsys.readouterr().err


def test_simple_cli_emits_machine_readable_json(capsys) -> None:
    assert (
        main(
            [
                "simple",
                "--principal",
                "1000",
                "--rate",
                "5",
                "--years",
                "2",
                "--format",
                "json",
            ]
        )
        == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload == {
        "calculation": "simple",
        "final_amount": "1100.00",
        "interest": "100.00",
    }


def test_compound_cli_json_keeps_decimal_values_as_strings(capsys) -> None:
    assert (
        main(
            [
                "compound",
                "--principal",
                "1000",
                "--rate",
                "5",
                "--years",
                "2",
                "--frequency",
                "12",
                "--format",
                "json",
            ]
        )
        == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["calculation"] == "compound"
    assert payload["interest"] == "104.94"
    assert payload["final_amount"] == "1104.94"
    assert isinstance(payload["final_amount"], str)


def test_effective_rate_cli_supports_json(capsys) -> None:
    assert (
        main(
            [
                "effective-rate",
                "--rate",
                "12",
                "--frequency",
                "12",
                "--format",
                "json",
            ]
        )
        == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload == {
        "calculation": "effective-rate",
        "effective_annual_rate": "12.68",
        "unit": "percent",
    }


def test_batch_cli_writes_results_csv(tmp_path, capsys) -> None:
    input_path = tmp_path / "scenarios.csv"
    output_path = tmp_path / "results.csv"
    input_path.write_text(
        "calculation,principal,rate,years,frequency\nsimple,1000,5,2,\n",
        encoding="utf-8",
    )

    assert (
        main(
            [
                "batch",
                "--input",
                str(input_path),
                "--output",
                str(output_path),
            ]
        )
        == 0
    )

    assert "Processed 1 row(s)." in capsys.readouterr().out
    with output_path.open(encoding="utf-8", newline="") as file:
        row = next(csv.DictReader(file))
    assert row["interest"] == "100"
    assert row["final_amount"] == "1100"
