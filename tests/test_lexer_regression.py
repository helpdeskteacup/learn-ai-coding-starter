import pytest

from sloperator.errors import LexicalError
from sloperator.lexer import tokenize


@pytest.mark.parametrize("character", ["@", "$", "?"])
def test_unexpected_character_message_is_spelled_correctly(character: str):
    with pytest.raises(LexicalError) as info:
        tokenize(character)

    assert info.value.message == f"unexpected character '{character}'"


def test_tab_escape_produces_a_tab_character():
    tokens = tokenize("“a\\tb”")

    assert tokens[0].literal == "a\tb"
