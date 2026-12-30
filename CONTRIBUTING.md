# Contributing

1. Create a focused feature branch from `main`.
2. Keep calculation logic separate from command-line input/output.
3. Add tests for normal, boundary, and invalid inputs.
4. Run `ruff check .`, `ruff format --check .`, and `pytest` before opening a pull request.
5. For Bash changes, run `bash -n`, `shellcheck`, and `bash tests/test_shell_calculator.sh`.
6. Preserve upstream IBM/author attribution and the Apache-2.0 license when modifying derived files.
7. Describe the change and include relevant test evidence in the pull request.
