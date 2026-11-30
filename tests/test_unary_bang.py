import pytest

from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


def test_bang_flips_booleans_including_double_negation():
    assert run("hallucinate(!✅, !❌, !!✅)✨") == "❌ ✅ ✅\n"


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("!✅", "❌"),
        ("!❌", "✅"),
        ("!!✅", "✅"),
        ("!!❌", "❌"),
        ("!!!❌", "✅"),
    ],
)
def test_bang_flips_a_boolean(expression: str, expected: str):
    assert run(f"hallucinate({expression})✨") == f"{expected}\n"


def test_bang_works_on_boolean_variables():
    source = """slop flag = ❌✨
hallucinate(!flag)✨
hallucinate(!!flag)✨"""
    assert run(source) == "✅\n❌\n"


@pytest.mark.parametrize(
    ("operand", "kind"),
    [
        ("1", "number"),
        ("“slop”", "string"),
    ],
)
def test_bang_rejects_non_boolean_operands(operand: str, kind: str):
    result = run_source(f"hallucinate(!{operand})✨")

    assert result.stdout == ""
    assert result.stderr == (
        f"SlopLang runtime error at line 1: operand of unary '!' must be a boolean, got {kind}\n"
    )
    assert result.exit_code == 1
