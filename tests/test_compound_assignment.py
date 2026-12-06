import pytest

from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    assert result.exit_code == 0
    return result.stdout


def runtime_error(source: str) -> str:
    result = run_source(source)
    assert result.exit_code == 1
    return result.stderr


def test_compound_assignment_adds_the_evaluated_right_hand_side():
    source = """slop n = 2✨
n += 3 * 4✨
hallucinate(n)✨"""
    assert run(source) == "14\n"


def test_compound_assignment_concatenates_strings():
    source = """slop greeting = “hello”✨
greeting += “ world”✨
hallucinate(greeting)✨"""
    assert run(source) == "hello world\n"


def test_compound_assignment_updates_the_nearest_binding():
    source = """slop score = 1✨
{
    slop score = 2✨
    {
        score += 3✨
    }
    hallucinate(score)✨
}
hallucinate(score)✨"""
    assert run(source) == "5\n1\n"


def test_compound_assignment_evaluates_the_right_hand_side_before_lookup():
    assert (
        runtime_error("n += missing✨")
        == "SlopLang runtime error at line 1: undefined variable 'missing'\n"
    )


def test_compound_assignment_to_an_undefined_name_is_an_error():
    assert runtime_error("n += 1✨") == "SlopLang runtime error at line 1: undefined variable 'n'\n"


def test_compound_assignment_to_loadbearing_is_an_error():
    source = """loadbearing x = 1✨
x += 1✨"""
    assert (
        runtime_error(source)
        == "SlopLang runtime error at line 2: cannot assign to loadbearing 'x'\n"
    )


@pytest.mark.parametrize(
    ("source", "message"),
    [
        (
            """slop n = 1✨
n += “one”✨""",
            "operands of '+=' must both be numbers or both be strings, got number and string",
        ),
        (
            """slop b = ✅✨
b += ❌✨""",
            "operands of '+=' must both be numbers or both be strings, got boolean and boolean",
        ),
    ],
)
def test_compound_assignment_rejects_incompatible_types(source: str, message: str):
    assert runtime_error(source) == f"SlopLang runtime error at line 2: {message}\n"
