import pytest

from sloperator.errors import SlopSyntaxError
from sloperator.lexer import Token, TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Assign, Binary, Literal


def parse_source(source: str):
    return parse(tokenize(source))


def test_plus_equal_is_a_single_token():
    assert [token.type for token in tokenize("n += 1✨")] == [
        TokenType.IDENTIFIER,
        TokenType.PLUS_EQUAL,
        TokenType.NUMBER,
        TokenType.SPARKLES,
        TokenType.EOF,
    ]


def test_lone_plus_is_still_a_plus_token():
    assert [token.type for token in tokenize("n + 1✨")] == [
        TokenType.IDENTIFIER,
        TokenType.PLUS,
        TokenType.NUMBER,
        TokenType.SPARKLES,
        TokenType.EOF,
    ]


def test_plus_equal_parses_as_an_assignment():
    (statement,) = parse_source("n += 3 * 4✨")

    assert isinstance(statement, Assign)
    assert isinstance(statement.operator, Token)
    assert statement.operator.type is TokenType.PLUS_EQUAL
    assert isinstance(statement.name, Token)
    assert statement.name.lexeme == "n"
    assert isinstance(statement.value, Binary)
    assert statement.value.operator.type is TokenType.STAR
    assert isinstance(statement.value.left, Literal) and statement.value.left.value == 3
    assert isinstance(statement.value.right, Literal) and statement.value.right.value == 4


def test_plain_assignment_still_parses():
    (statement,) = parse_source("n = 1✨")

    assert isinstance(statement, Assign)
    assert statement.operator.type is TokenType.EQUAL


def test_plus_equal_requires_an_expression():
    with pytest.raises(SlopSyntaxError, match=r"expected an expression, found '✨'"):
        parse_source("n += ✨")


def test_plus_equal_is_not_an_expression():
    with pytest.raises(SlopSyntaxError, match=r"expected '\)' after arguments, found '\+='"):
        parse_source("hallucinate(n += 1)✨")
