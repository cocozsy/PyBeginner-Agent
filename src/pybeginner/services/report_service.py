from __future__ import annotations
from pybeginner.models.learner import KnowledgeState
from pybeginner.models.report import LearningReport
from pybeginner.data.seed_resources import RESOURCES
from pybeginner.core.mastery import is_weak
from datetime import datetime, timezone


def generate_report(
    learner_id: str,
    session_concept_ids: list[str],
    states: dict[str, KnowledgeState],
    failed_exercise_ids: list[str] | None = None,
) -> LearningReport:
    mastered = [cid for cid in session_concept_ids if not is_weak(states.get(cid, KnowledgeState(learner_id=learner_id, concept_id=cid)))]
    weak = [cid for cid in session_concept_ids if is_weak(states.get(cid, KnowledgeState(learner_id=learner_id, concept_id=cid)))]

    error_patterns: list[str] = []
    for cid in session_concept_ids:
        state = states.get(cid)
        if state and state.recent_error_types:
            for err in set(state.recent_error_types):
                pattern = f"{cid}: {err}"
                if pattern not in error_patterns:
                    error_patterns.append(pattern)

    next_steps: list[str] = []
    if weak:
        next_steps.append(f"重点复习薄弱知识点：{', '.join(weak)}")
    if mastered:
        next_steps.append(f"在已掌握的基础上继续学习后续概念")
    next_steps.append("完成今日练习后，尝试不看提示独立完成一道题")

    recommended_resource_ids = _recommend_resources(weak or session_concept_ids)

    return LearningReport(
        learner_id=learner_id,
        session_concepts=session_concept_ids,
        mastered_concepts=mastered,
        weak_concepts=weak,
        error_patterns=error_patterns,
        next_steps=next_steps,
        recommended_resources=recommended_resource_ids,
        review_exercises=failed_exercise_ids or [],
        created_at=datetime.now(timezone.utc),
    )


def _recommend_resources(concept_ids: list[str], top_n: int = 5) -> list[str]:
    scored = []
    for r in RESOURCES:
        overlap = len(set(r.concept_ids) & set(concept_ids))
        if overlap > 0:
            scored.append((overlap, r.difficulty, r.id))
    scored.sort(key=lambda x: (-x[0], x[1]))
    return [rid for _, _, rid in scored[:top_n]]
