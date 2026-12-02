"""Exact-output tests for programs in examples/."""

from pathlib import Path

from sloperator.runner import RunResult, run_source

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


def run_example(name: str) -> RunResult:
    source = (EXAMPLES / f"{name}.slop").read_text(encoding="utf-8")
    return run_source(source)


def test_arithmetic_output():
    assert run_example("arithmetic") == RunResult(
        stdout="7\n",
        stderr="",
        exit_code=0,
    )


def test_equality_output():
    assert run_example("equality") == RunResult(
        stdout="✅\n❌\n❌\n",
        stderr="",
        exit_code=0,
    )


def test_short_circuit_output():
    assert run_example("short-circuit") == RunResult(
        stdout="❌\n✅\n",
        stderr="",
        exit_code=0,
    )
