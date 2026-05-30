from pybeginner.models.learner import KnowledgeState
from pybeginner.services.report_service import generate_report


def _states(concept_ids, mastery_map=None):
    mastery_map = mastery_map or {}
    return {
        cid: KnowledgeState(
            learner_id="test",
            concept_id=cid,
            mastery=mastery_map.get(cid, 0.0),
        )
        for cid in concept_ids
    }


def test_report_includes_practiced_concepts():
    concepts = ["variables", "conditionals"]
    states = _states(concepts, {"variables": 0.6, "conditionals": 0.2})
    report = generate_report("test", concepts, states)
    assert set(report.session_concepts) == set(concepts)


def test_report_includes_weak_concepts():
    concepts = ["variables", "loops_for"]
    states = _states(concepts, {"variables": 0.6, "loops_for": 0.1})
    report = generate_report("test", concepts, states)
    assert "loops_for" in report.weak_concepts
    assert "variables" not in report.weak_concepts


def test_report_includes_next_steps():
    concepts = ["variables"]
    states = _states(concepts, {"variables": 0.1})
    report = generate_report("test", concepts, states)
    assert len(report.next_steps) > 0


def test_report_includes_recommended_resources():
    concepts = ["loops_for"]
    states = _states(concepts, {"loops_for": 0.1})
    report = generate_report("test", concepts, states)
    assert len(report.recommended_resources) > 0


def test_report_includes_review_exercises():
    concepts = ["functions"]
    states = _states(concepts)
    report = generate_report("test", concepts, states, failed_exercise_ids=["func_01"])
    assert "func_01" in report.review_exercises
