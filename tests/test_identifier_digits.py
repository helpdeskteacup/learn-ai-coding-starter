"""Regression tests for identifiers containing digits (GitHub issue #1)."""

from sloperator.runner import run_source


def test_variable_names_may_contain_digits():
    source = """slop score2 = 40✨
score2 = score2 + 2✨
hallucinate(score2)✨"""

    result = run_source(source)

    assert result.stdout == "42\n"
    assert result.stderr == ""
    assert result.exit_code == 0


def test_function_and_parameter_names_may_contain_digits():
    source = """clanker add2(a1, b2) {
    ship a1 + b2✨
}
hallucinate(add2(40, 2))✨"""

    result = run_source(source)

    assert result.stdout == "42\n"
    assert result.stderr == ""
    assert result.exit_code == 0


def test_identifier_cannot_start_with_a_digit():
    result = run_source("slop 2score = 40✨")

    assert result.exit_code == 1
    assert result.stderr.rstrip("\n") == (
        "SlopLang syntax error at line 1: expected a variable name after 'slop', found '2'"
    )
