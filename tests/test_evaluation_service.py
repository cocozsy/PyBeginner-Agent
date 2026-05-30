from pybeginner.services.evaluation_service import evaluate
from pybeginner.data.seed_exercises import EXERCISE_MAP


def _ex(eid):
    return EXERCISE_MAP[eid]


def test_correct_submission_passes():
    ex = _ex("var_01")
    result = evaluate(ex, "a = 10\nb = 20\na, b = b, a\nprint(a, b)")
    assert result.passed
    assert result.score == 1.0


def test_wrong_submission_fails():
    ex = _ex("var_01")
    result = evaluate(ex, "a = 10\nb = 20\nprint(a, b)")  # not swapped
    assert not result.passed
    assert result.score < 1.0


def test_hidden_tests_not_exposed():
    ex = _ex("var_01")
    result = evaluate(ex, "a = 10\nb = 20\nprint(a, b)")
    for r in result.public_test_results:
        if r.get("hidden"):
            assert "message" not in r or r.get("message") == "hidden"


def test_evaluation_generates_weak_concepts():
    ex = _ex("loop_01")
    result = evaluate(ex, "for i in range(5):\n    print(i)")  # prints 0-4, not 1-5
    assert not result.passed
    assert len(result.suspected_weak_concepts) > 0


def test_syntax_error_detected():
    ex = _ex("var_01")
    result = evaluate(ex, "a = \nb = 20")
    assert not result.passed
    assert result.error_type is not None


def test_timeout_detected():
    ex = _ex("loop_01")
    result = evaluate(ex, "while True:\n    pass")
    assert not result.passed
    assert result.error_type == "TimeoutError"
