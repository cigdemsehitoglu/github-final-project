# Interest Calculator

[![Interest Calculator CI](https://github.com/cigdemsehitoglu/github-final-project/actions/workflows/ci.yml/badge.svg)](https://github.com/cigdemsehitoglu/github-final-project/actions/workflows/ci.yml)

A small Python and Bash command-line application for calculating simple and compound interest. The project extends the IBM Skills Network Git and GitHub learning exercise with explicit input validation, decimal arithmetic, automated tests, and continuous integration.

> **Project status:** Early-stage educational software project. It is not a banking, accounting, investment, or production financial system. Results exclude taxes, fees, inflation, payment timing conventions, and jurisdiction-specific financial rules.

## Features

- Simple interest and final amount calculation.
- Compound interest with configurable compounding frequency (annual, monthly, and other positive integer periods per year).
- Effective annual rate (EAR) conversion from a nominal annual percentage rate and compounding frequency.
- CSV batch processing for multiple simple and compound scenarios in one command.
- Optional machine-readable JSON output for individual Python CLI calculations; decimal values are serialized as strings to avoid binary floating-point conversion.
- `Decimal` arithmetic in Python; CLI display results are rounded to two decimal places using `ROUND_HALF_UP`, while batch CSV output preserves calculated Decimal precision.
- Validation for negative, malformed, and non-finite numeric inputs.
- A Bash simple-interest implementation using `bc` for decimal calculations.
- Automated Python tests, Bash checks, Ruff, ShellCheck, and GitHub Actions CI.

## Mathematical models

Simple interest:

\[
I = \frac{P \times r \times t}{100}, \qquad A = P + I
\]

Compound interest:

\[
A = P\left(1 + \frac{r}{100n}\right)^{nt}, \qquad I = A - P
\]

Effective annual rate:

\[
EAR = 100\left[\left(1 + \frac{r}{100n}\right)^n - 1\right]
\]

Where `P` is the principal, `r` is the annual nominal rate in percent, `t` is the duration in years, `n` is the number of compounding periods per year, `I` is interest earned, and `A` is the final amount.

Inputs must be finite and non-negative. Compounding frequency must be a positive integer. Fractional durations are supported. A zero principal, rate, or duration produces zero interest.

## Requirements

- Python 3.11 or later.
- Bash for the shell implementation.
- `bc` to run the Bash calculator and its tests.
- `pytest`, `pytest-cov`, and `ruff` for development checks (installed by the optional `dev` dependency group).
- `shellcheck` for the shell lint check.

## Installation

```bash
git clone https://github.com/cigdemsehitoglu/github-final-project.git
cd github-final-project
python -m venv .venv
```

Activate the virtual environment, then install the package and development tools:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
# .\.venv\Scripts\Activate.ps1

python -m pip install -e ".[dev]"
```

## Usage

Simple interest:

```bash
python -m interest_calculator simple --principal 1000 --rate 5 --years 2
```

Expected result:

```text
Interest earned: 100.00
Final amount: 1100.00
```

Annual compound interest:

```bash
python -m interest_calculator compound --principal 1000 --rate 5 --years 2 --frequency 1
```

Monthly compound interest:

```bash
python -m interest_calculator compound --principal 1000 --rate 5 --years 2 --frequency 12
```

Expected monthly-compounding result (rounded for display):

```text
Interest earned: 104.94
Final amount: 1104.94
```

Convert a 12% nominal annual rate compounded monthly to an effective annual rate:

```bash
python -m interest_calculator effective-rate --rate 12 --frequency 12
```

Expected result:

```text
Effective annual rate: 12.68%
```

Use `--format json` to produce a predictable machine-readable response without parsing display text:

```bash
python -m interest_calculator compound --principal 1000 --rate 5 --years 2 --frequency 12 --format json
```

Expected JSON:

```json
{
  "calculation": "compound",
  "final_amount": "1104.94",
  "interest": "104.94"
}
```

Numeric results are strings in JSON so consumers can parse them as decimal values without first converting through a binary float. Errors remain on standard error and return a non-zero exit code.

### Batch calculations from CSV

Create an input file with one row per scenario. The required columns are `calculation`, `principal`, `rate`, and `years`. The optional `frequency` column sets periods per year for compound rows; it defaults to `1` (annual compounding) when omitted or blank.

Example `scenarios.csv`:

```csv
calculation,principal,rate,years,frequency
simple,1000,5,2,
compound,1000,5,2,12
```

Run the batch:

```bash
python -m interest_calculator batch --input scenarios.csv --output results.csv
```

The results file contains the input scenario fields plus `interest` and `final_amount`. Unlike the human-readable CLI output, CSV results retain the full Decimal calculation precision rather than rounding to display cents. Invalid rows stop the batch with a line-numbered error; a results file is written only after every input row has validated and calculated successfully.

Bash simple interest (requires `bc`):

```bash
bash scripts/simple-interest.sh 1000 5 2
```

Or run it without arguments to enter the three values interactively.

## Quality checks

```bash
ruff check .
ruff format --check .
pytest --cov=interest_calculator --cov-report=term-missing
bash -n scripts/simple-interest.sh tests/test_shell_calculator.sh
bash tests/test_shell_calculator.sh
```

Run ShellCheck separately:

```bash
shellcheck scripts/simple-interest.sh tests/test_shell_calculator.sh
```

GitHub Actions runs Python checks on Python 3.11, 3.12, and 3.13, and runs Bash syntax, ShellCheck, and calculation tests on Ubuntu.

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. It explains the project's branch conventions, testing expectations, upstream attribution requirements, and the evidence to include with a change.

## Project layout

```text
src/interest_calculator/   Calculation logic, validation, and CLI
scripts/                   Bash implementation
tests/                     Python and Bash tests
.github/workflows/         Continuous integration
NOTICE.md                  Upstream attribution
LICENSE                    Apache License 2.0
```

## Attribution and license

This repository is a fork of the IBM Developer Skills Network project linked in [NOTICE.md](NOTICE.md). The original IBM license and attribution remain in place. The existing Apache License 2.0 is preserved in [LICENSE](LICENSE). The package structure, decimal-based calculation and validation logic, CLI, tests, shell improvements, and CI workflow are additions in this repository; see the Git history for the specific changes.

## Scope

This project is an educational demonstration of programming fundamentals, decimal arithmetic, command-line interfaces, input validation, testing, and GitHub Actions. It does not provide financial advice or guarantee real-world financial outcomes.
