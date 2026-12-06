from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


def test_nested_block_assignment_updates_nearest_binding():
    source = """slop score = 1✨
{
    slop score = 2✨
    {
        score = 3✨
    }
    hallucinate(score)✨
}
hallucinate(score)✨"""
    assert run(source) == "3\n1\n"


def test_nested_block_reads_enclosing_block_variable():
    source = """{
    slop label = “nested”✨
    {
        hallucinate(label)✨
    }
}"""
    assert run(source) == "nested\n"
