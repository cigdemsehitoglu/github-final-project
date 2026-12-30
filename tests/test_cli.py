from interest_calculator.cli import main


def test_simple_cli_displays_interest_and_final_amount(capsys) -> None:
    assert main(["simple", "--principal", "1000", "--rate", "5", "--years", "2"]) == 0
    output = capsys.readouterr().out
    assert "Interest earned: 100.00" in output
    assert "Final amount: 1100.00" in output


def test_compound_cli_supports_monthly_compounding(capsys) -> None:
    assert main(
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
    ) == 0
    output = capsys.readouterr().out
    assert "Interest earned: 104.94" in output
    assert "Final amount: 1104.94" in output


def test_cli_reports_invalid_values_without_traceback(capsys) -> None:
    assert main(["simple", "--principal", "-1", "--rate", "5", "--years", "2"]) == 2
    captured = capsys.readouterr()
    assert "Error:" in captured.err
    assert "Traceback" not in captured.err
