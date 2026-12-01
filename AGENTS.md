# Sloperator

A tree-walking interpreter for SlopLang, written in Python.

## Project layout

- `sloperator.py` — command-line entrypoint (`uv run sloperator.py examples/hello.slop`)
- `sloperator/lexer/` — source text to tokens
- `sloperator/parser/` — tokens to AST
- `sloperator/evaluator/` — AST to values
- `sloperator/runner.py` — runs source through all three stages
- `tests/` — pytest suite; `examples/` — sample `.slop` programs; `playground/` — web editor

## Validation

After any code change, run the formatter (`uv run ruff format`) before doing anything else.

Run all four from the project root before finishing a change:

1. `uv run pytest`
2. `uv run ruff format --check`
3. `uv run ruff check`
4. `uv run ty check`

To run only the comparison tests: `uv run pytest tests/test_comparisons.py`

## Regression tests

Add a regression test whenever you fix a bug: reproduce the specific failure in `tests/` so it
fails before the fix and passes after. Also add tests for new language behavior, such as a new
syntax form or evaluation rule, covering both the success case and its error case.

## Language behavior

The full specification — slop words, values, variables, and control flow — is in
[docs/spec.md](docs/spec.md). Consult it when changing or questioning language behavior.
