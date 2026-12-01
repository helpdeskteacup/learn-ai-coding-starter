import pytest

from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    assert result.exit_code == 0
    return result.stdout


def test_empty_string_on_the_left_concatenates():
    assert run("hallucinate(“” + “slop”)✨") == "slop\n"


def test_empty_string_on_the_right_concatenates():
    assert run("hallucinate(“slop” + “”)✨") == "slop\n"


def test_concatenation_preserves_unicode_text():
    assert run("hallucinate(“café” + “✨”)✨") == "café✨\n"


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("“” + “slop”", "slop"),
        ("“slop” + “”", "slop"),
        ("“café” + “✨”", "café✨"),
    ],
)
def test_string_addition_results(expression: str, expected: str):
    assert run(f"hallucinate({expression})✨") == f"{expected}\n"
