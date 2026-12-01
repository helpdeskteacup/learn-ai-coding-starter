---
name: create-test-program
description: Add a runnable SlopLang example and exact-output test for a language feature
---

# Create a Test Program

Use this when asked to add a test program for a SlopLang language feature.

## Workflow

1. **Read the specification.** Read `docs/spec.md` and find the section covering the feature.
   Note its syntax, evaluation rules, output formatting, and error behavior. If the implementation
   and the spec disagree, report the discrepancy instead of writing a test that locks in the wrong
   behavior.
2. **Write the example.** Create a focused program in `examples/` with a descriptive name such as
   `examples/string_concat.slop`. The example should demonstrate the feature directly, use real
   SlopLang syntax (`“ ”` strings, `✨` terminators, `—` comments), and print deterministic output
   with `hallucinate(...)✨`.
3. **Run the example and capture its exact output.** Run:

   ```bash
   uv run sloperator.py examples/<feature>.slop
   ```

   Copy the output exactly, including blank lines and trailing newlines. Do not guess the expected
   output.
4. **Add an exact-output test.** Add a test to `tests/test_example_outputs.py` that runs the
   example with `run_source` and asserts the exact `stdout`, an empty `stderr`, and exit code `0`.
   If the test file does not exist, create it using the pattern below. Name the test after the
   example, for example `test_string_concat_output`.
5. **Validate.** Run `uv run ruff format` first, then:

   ```bash
   uv run pytest tests/test_example_outputs.py
   ```

   Finish by running the full checks from `AGENTS.md`: `uv run pytest`,
   `uv run ruff format --check`, `uv run ruff check`, and `uv run ty check`.

## Test file pattern

```python
"""Exact-output tests for programs in examples/."""

from pathlib import Path

from sloperator.runner import RunResult, run_source

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


def run_example(name: str) -> RunResult:
    source = (EXAMPLES / f"{name}.slop").read_text(encoding="utf-8")
    return run_source(source)


def test_<feature>_output():
    assert run_example("<feature>") == RunResult(
        stdout="<exact output including newlines>",
        stderr="",
        exit_code=0,
    )
```

If the feature's expected behavior includes an error, also add a separate test asserting the exact
error message and exit code, following the existing tests in `tests/test_errors.py`.
