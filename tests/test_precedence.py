import pytest

from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Binary, ExprStmt
from sloperator.runner import run_source


def only_expression(source: str):
    (statement,) = parse(tokenize(source))
    assert isinstance(statement, ExprStmt)
    return statement.expression


def test_multiplication_binds_tighter_than_addition():
    expr = only_expression("1 + 2 * 3✨")
    assert isinstance(expr, Binary) and expr.operator.type is TokenType.PLUS
    assert isinstance(expr.right, Binary) and expr.right.operator.type is TokenType.STAR


def test_multiplication_binds_tighter_than_addition_on_the_left():
    expr = only_expression("1 * 2 + 3✨")
    assert isinstance(expr, Binary) and expr.operator.type is TokenType.PLUS
    assert isinstance(expr.left, Binary) and expr.left.operator.type is TokenType.STAR


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("2 + 3 * 4", "14"),
        ("2 * 3 + 4", "10"),
        ("20 - 3 * 4", "8"),
    ],
)
def test_multiplication_is_evaluated_before_addition(expression: str, expected: str):
    result = run_source(f"hallucinate({expression})✨")
    assert (result.stdout, result.stderr, result.exit_code) == (f"{expected}\n", "", 0)
