import pytest

from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


def test_comparison_binds_tighter_than_equality():
    assert run("hallucinate(1 < 2 == ✅)✨") == "✅\n"


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("1 < 2 == ✅", "✅"),
        ("✅ == 1 < 2", "✅"),
        ("❌ == 1 < 2", "❌"),
        ("1 < 2 != ❌", "✅"),
    ],
)
def test_comparison_precedence_in_both_operand_positions(expression: str, expected: str):
    assert run(f"hallucinate({expression})✨") == f"{expected}\n"
