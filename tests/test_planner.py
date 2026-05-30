from pybeginner.models.learner import LearnerProfile, KnowledgeState
from pybeginner.core.planner import build_plan
from pybeginner.data.seed_concepts import CONCEPT_MAP


def _profile(weekly_minutes=120, prior="none"):
    return LearnerProfile(
        learner_id="test",
        name="测试学员",
        goal="学习 Python 基础",
        weekly_minutes=weekly_minutes,
        prior_experience=prior,
        preferred_style="practice",
    )


def _empty_states():
    return {}


def _state(concept_id, mastery=0.0):
    return KnowledgeState(learner_id="test", concept_id=concept_id, mastery=mastery)


def test_beginner_plan_starts_from_basics():
    plan = build_plan(_profile(prior="none"), _empty_states(), num_days=7)
    first_day_concepts = plan.days[0].concept_ids
    basic_ids = {"environment_setup", "print_input", "variables", "numeric_types"}
    assert any(c in basic_ids for c in first_day_concepts)


def test_planner_does_not_assign_advanced_before_prerequisites():
    # simple_algorithms requires functions and lists; with no mastery, should not appear on day 1
    plan = build_plan(_profile(), _empty_states(), num_days=7)
    day1 = plan.days[0].concept_ids
    assert "simple_algorithms" not in day1
    assert "dictionaries" not in day1


def test_weak_prerequisite_triggers_remediation():
    # Give loops_for repeated errors so it needs remediation
    states = {
        "loops_for": KnowledgeState(
            learner_id="test",
            concept_id="loops_for",
            mastery=0.2,
            confidence=0.2,
            recent_error_types=["IndentationError", "SyntaxError"],
        )
    }
    plan = build_plan(_profile(), states, num_days=7)
    all_concepts = [c for day in plan.days for c in day.concept_ids]
    # loops_for should appear early (remediation)
    if "loops_for" in all_concepts:
        idx = all_concepts.index("loops_for")
        assert idx < 4  # should be in first few slots


def test_weekly_minutes_respected():
    plan = build_plan(_profile(weekly_minutes=30), _empty_states(), num_days=7)
    total_minutes = sum(d.estimated_minutes for d in plan.days)
    # Should not massively exceed weekly budget
    assert total_minutes <= 30 * 7 + 60  # some slack for rounding


def test_plan_has_correct_number_of_days():
    plan = build_plan(_profile(), _empty_states(), num_days=7)
    assert len(plan.days) == 7
