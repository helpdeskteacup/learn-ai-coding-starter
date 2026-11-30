from io import StringIO

from sloperator.evaluator import Interpreter
from sloperator.evaluator.environment import BindingKind
from sloperator.evaluator.values import Builtin, Value
from sloperator.lexer import tokenize
from sloperator.parser import parse


def test_builtins_receive_arguments_as_a_tuple():
    received: list[tuple[Value, ...]] = []

    def capture(arguments: tuple[Value, ...], line: int) -> Value:
        received.append(arguments)
        return None

    interpreter = Interpreter(StringIO())
    interpreter.globals.declare("capture", Builtin("capture", capture), BindingKind.IMMUTABLE, 0)
    interpreter.run(parse(tokenize("capture(1 + 2, ✅)✨\ncapture()✨")))

    assert received == [(3, True), ()]
    assert all(isinstance(arguments, tuple) for arguments in received)
