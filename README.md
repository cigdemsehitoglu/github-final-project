# Interest Calculator

A small Python and Bash command-line application for simple and compound interest calculations. It demonstrates mathematical correctness, decimal arithmetic, input validation, automated tests, code quality checks, and GitHub Actions.

> **Project scope:** Educational software engineering project. It is not a banking, accounting, investment, or financial-advice product. Calculations do not include taxes, fees, inflation, day-count conventions, or jurisdiction-specific rules.

## Features

- Simple interest and compound interest calculations.
- Annual and configurable compounding frequency (including monthly).
- Separate interest-earned and final-amount results.
- Decimal-based calculations and explicit two-decimal, round-half-up presentation.
- Validation for negative, malformed, non-finite, and unsupported inputs.
- Python package and command-line interface.
- Bash simple-interest implementation using `bc`.
- Automated Python and Bash tests, Ruff, ShellCheck, and GitHub Actions CI.

## Mathematical models

**Simple interest**

\[
I = \frac{P \times r \times t}{100}, \qquad A = P + I
\]

**Compound interest**

\[
A = P\left(1 + \frac{r}{100n}\right)^{nt}, \qquad I = A - P
\]

Where:

- \(P\): principal amount
- \(r\): annual interest rate in percent
- \(t\): duration in years
- \(n\): compounding periods per year
- \(I\): interest earned
- \(A\): final amount

Principal, annual rate, and duration must be finite and non-negative. Compounding frequency must be a positive integer. Python callers should pass decimal strings, integers, or `Decimal` values; binary floating-point inputs are deliberately rejected.

## Example

For a principal of 1,000, an annual rate of 5%, and a duration of 2 years:

| Method | Interest earned | Final amount |
| --- | ---: | ---: |
| Simple interest | 100.00 | 1,100.00 |
| Annual compounding | 102.50 | 1,102.50 |
| Monthly compounding | 104.94 | 1,104.94 |

## Requirements

- Python 3.11 or newer.
- Bash for the shell implementation.
- `bc` to run the Bash calculator.
- ShellCheck is used by CI to lint shell scripts.

## Installation

```bash
git clone https://github.com/cigdemsehitoglu/github-final-project.git
cd github-final-project
python -m venv .venv
```

Activate the virtual environment, then install the package and development tools:

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

**Linux / macOS**

```bash
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Usage

Calculate simple interest:

```bash
python -m interest_calculator simple --principal 1000 --rate 5 --years 2
```

Calculate compound interest annually:

```bash
python -m interest_calculator compound --principal 1000 --rate 5 --years 2 --frequency 1
```

Calculate compound interest monthly:

```bash
python -m interest_calculator compound --principal 1000 --rate 5 --years 2 --frequency 12
```

Run the Bash simple-interest implementation (requires `bc`):

```bash
bash scripts/simple-interest.sh 1000 5 2
```

The original root-level `simple-interest.sh` remains as a compatibility entry point. It accepts the same three arguments or prompts interactively when run without arguments. The root-level `compound_interest.py` remains as a compatibility entry point for the original yearly-compounding example.

## Development checks

```bash
python -m pytest
ruff check .
ruff format --check .
bash tests/test_shell_calculator.sh
```

The GitHub Actions workflow runs the Python test and quality gates across Python 3.11–3.14, and checks the Bash scripts with ShellCheck and shell tests.

## Project structure

```text
src/interest_calculator/   Calculation, validation, formatting, and CLI modules
scripts/                   Bash implementation
tests/                     Python and Bash automated tests
.github/workflows/         Continuous integration
```

## Attribution and license

This repository is a fork of the IBM Skills Network [Introduction to Git and GitHub](https://github.com/ibm-developer-skills-network/mcino-Introduction-to-Git-and-GitHub) learning project. The original IBM attribution and Upkar Lidder (IBM) author notices are retained in the adapted starter entry points. The repository's Apache License 2.0 is preserved.

See [ATTRIBUTION.md](ATTRIBUTION.md) for the distinction between the upstream starter material and the additions in this repository. The former `© 2022 XYZ, Inc.` placeholder has been removed because it did not identify the upstream copyright holder.

## License

Apache License 2.0. See [LICENSE](LICENSE).
