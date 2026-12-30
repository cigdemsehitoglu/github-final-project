# Contributing

Thanks for considering an improvement to Interest Calculator.

## Development setup

Use Python 3.11 or newer. Create and activate a virtual environment, then install the project and development dependencies:

```bash
python -m pip install -e ".[dev]"
```

The Bash calculator requires Bash and `bc`. CI installs ShellCheck for static shell analysis.

## Before opening a pull request

Run the relevant checks:

```bash
python -m pytest
ruff check .
ruff format --check .
bash tests/test_shell_calculator.sh
```

Keep calculations independent from CLI presentation. Use `Decimal` or decimal strings for Python API inputs; do not introduce binary floating-point arithmetic into monetary calculations. Add tests for normal, boundary, and invalid inputs when changing calculation or validation behavior.

## Pull requests

- Use a focused feature branch and a descriptive commit message.
- Explain the behavior change and the tests run.
- Preserve upstream IBM and original-author attribution when modifying adapted starter files.
- Do not add external dependencies unless a concrete requirement justifies them.
- Do not describe this educational calculator as a production financial system or as investment advice.
