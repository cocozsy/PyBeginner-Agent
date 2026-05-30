from pybeginner.models.learner import KnowledgeState
from pybeginner.core.mastery import (
    update_mastery_correct,
    update_mastery_wrong,
    update_mastery_diagnostic_correct,
    update_mastery_diagnostic_wrong,
    is_weak,
    clamp,
)


def _state(mastery=0.0, confidence=0.1, errors=None):
    return KnowledgeState(
        learner_id="test",
        concept_id="variables",
        mastery=mastery,
        confidence=confidence,
        recent_error_types=errors or [],
    )


def test_correct_increases_mastery():
    s = _state(mastery=0.3)
    s2 = update_mastery_correct(s, used_hint=False)
    assert s2.mastery > s.mastery


def test_correct_with_hint_smaller_delta():
    s = _state(mastery=0.3)
    s_no_hint = update_mastery_correct(s, used_hint=False)
    s_hint = update_mastery_correct(s, used_hint=True)
    assert s_hint.mastery < s_no_hint.mastery


def test_wrong_does_not_increase_mastery():
    s = _state(mastery=0.3)
    s2 = update_mastery_wrong(s, error_type="SyntaxError")
    assert s2.mastery == s.mastery


def test_repeated_errors_reduce_confidence():
    s = _state(confidence=0.5, errors=["SyntaxError", "SyntaxError"])
    s2 = update_mastery_wrong(s, error_type="SyntaxError")
    assert s2.confidence < s.confidence


def test_mastery_stays_in_bounds():
    s = _state(mastery=0.95)
    s2 = update_mastery_correct(s, used_hint=False)
    assert 0.0 <= s2.mastery <= 1.0

    s3 = _state(mastery=0.05, confidence=0.05)
    s4 = update_mastery_wrong(s3, error_type="NameError")
    assert 0.0 <= s4.mastery <= 1.0
    assert 0.0 <= s4.confidence <= 1.0


def test_diagnostic_correct_increases_mastery():
    s = _state(mastery=0.0)
    s2 = update_mastery_diagnostic_correct(s)
    assert s2.mastery > 0.0


def test_diagnostic_wrong_no_mastery_gain():
    s = _state(mastery=0.2)
    s2 = update_mastery_diagnostic_wrong(s)
    assert s2.mastery == s.mastery


def test_is_weak():
    assert is_weak(_state(mastery=0.3))
    assert not is_weak(_state(mastery=0.5))


def test_clamp():
    assert clamp(1.5, 0.0, 1.0) == 1.0
    assert clamp(-0.1, 0.0, 1.0) == 0.0
    assert clamp(0.5, 0.0, 1.0) == 0.5
