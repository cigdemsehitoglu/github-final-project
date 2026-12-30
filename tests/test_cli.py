import pytest

from interest_calculator.cli import main


def test_simple_cli_prints_interest_and_final_amount(
    capsys: pytest.CaptureFixture[str],
) -> None:
    exit_code = main(
        ["simple", "--principal", "1000", "--rate", "5", "--years", "2"]
    )

    output = capsys.readouterr().out
    assert exit_code == 0
    assert "Interest earned: 100.00" in output
    assert "Final amount: 1,100.00" in output


def test_compound_cli_supports_monthly_frequency(
    capsys: pytest.CaptureFixture[str],
) -> None:
    exit_code = main(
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

    output = capsys.readouterr().out
    assert exit_code == 0
    assert "Interest earned: 104.94" in output
    assert "Final amount: 1,104.94" in output


def test_cli_rejects_negative_principal() -> None:
    with pytest.raises(SystemExit) as exc_info:
        main(["simple", "--principal", "-1", "--rate", "5", "--years", "2"])

    assert exc_info.value.code == 2
