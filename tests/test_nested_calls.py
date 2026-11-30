from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


def test_call_as_argument_to_another_call():
    source = """clanker add(left, right) {
    ship left + right✨
}
clanker double(n) {
    ship n * 2✨
}
hallucinate(double(add(20, 22)))✨"""
    assert run(source) == "84\n"
