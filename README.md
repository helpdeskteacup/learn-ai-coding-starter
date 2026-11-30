# Sloperator

A tree-walking interpreter for [SlopLang](docs/spec.md), written in Python.

## Usage

```bash
uv run sloperator.py examples/fib.slop              # run a program
uv run sloperator.py --check path/to/program.slop   # parse without executing
uv run pytest                                       # tests
uv run ruff format --check                          # formatting
uv run ruff check                                   # linting
uv run ty check                                     # type checking
```

Files use the `.slop` extension. `--check` exits `0` when the file parses, or prints the lexical or syntax error and exits `1`.

## Playground

```bash
uv run playground/server.py
```

Then open <http://localhost:8080>.

## Layout

- `sloperator.py` — command-line entrypoint
- `sloperator/lexer/`, `sloperator/parser/`, `sloperator/evaluator/` — source text to tokens to AST to values
- `sloperator/runner.py` — runs source through all three stages
- `examples/`, `tests/`, `playground/` — sample programs, pytest suite, and web editor

## Language Reference

The full specification — slop words, values, variables, and control flow — is in [docs/spec.md](docs/spec.md).
