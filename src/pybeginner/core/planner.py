from __future__ import annotations
from pybeginner.models.learner import Concept, LearnerProfile, KnowledgeState
from pybeginner.models.report import LearningPlan, PlanDay
from pybeginner.data.seed_concepts import CONCEPT_MAP


_MINUTES_PER_CONCEPT = 30
_MAX_CONCEPTS_PER_DAY = 2


def _prerequisites_met(concept: Concept, states: dict[str, KnowledgeState], threshold: float = 0.4) -> bool:
    unmet = sum(
        1 for pid in concept.prerequisites
        if states.get(pid, KnowledgeState(learner_id="", concept_id=pid)).mastery < threshold
    )
    return unmet <= 2


def _needs_remediation(concept_id: str, states: dict[str, KnowledgeState]) -> bool:
    state = states.get(concept_id)
    if not state:
        return False
    recent = state.recent_error_types
    return len(recent) >= 2 and state.mastery < 0.5


def build_plan(
    profile: LearnerProfile,
    states: dict[str, KnowledgeState],
    num_days: int = 7,
) -> LearningPlan:
    available_minutes = profile.weekly_minutes * num_days // 7

    # Determine concept order: topological by level, then by mastery (lowest first)
    all_concepts = list(CONCEPT_MAP.values())
    all_concepts.sort(key=lambda c: (c.level, states.get(c.id, KnowledgeState(learner_id="", concept_id=c.id)).mastery))

    # For zero-basis learners, always start with basics
    is_zero_basis = profile.prior_experience.lower() in ("none", "零基础", "no", "")
    if is_zero_basis:
        priority_ids = ["environment_setup", "print_input", "variables", "numeric_types"]
    else:
        priority_ids = []

    # Build ordered list: remediation first, then priority, then rest
    remediation = [c.id for c in all_concepts if _needs_remediation(c.id, states)]
    ordered: list[str] = []
    for cid in remediation:
        if cid not in ordered:
            ordered.append(cid)
    for cid in priority_ids:
        if cid not in ordered:
            ordered.append(cid)
    for c in all_concepts:
        if c.id not in ordered and _prerequisites_met(c, states):
            ordered.append(c.id)

    # Distribute across days
    days: list[PlanDay] = []
    minutes_used = 0
    concept_idx = 0
    risk_notes: list[str] = []

    for day_num in range(1, num_days + 1):
        day_concepts: list[str] = []
        day_minutes = 0

        while concept_idx < len(ordered) and len(day_concepts) < _MAX_CONCEPTS_PER_DAY:
            cid = ordered[concept_idx]
            needed = _MINUTES_PER_CONCEPT
            if minutes_used + needed > available_minutes:
                risk_notes.append(f"时间不足，{cid} 可能无法在计划内完成")
                break
            day_concepts.append(cid)
            day_minutes += needed
            minutes_used += needed
            concept_idx += 1

        if not day_concepts and concept_idx < len(ordered):
            # Force at least one concept per day if time allows
            day_concepts.append(ordered[concept_idx])
            concept_idx += 1

        activities = _build_activities(day_concepts, day_num)
        days.append(PlanDay(day=day_num, concept_ids=day_concepts, activities=activities, estimated_minutes=day_minutes or _MINUTES_PER_CONCEPT))

    target_concepts = [c for day in days for c in day.concept_ids]
    rationale = _build_rationale(profile, is_zero_basis, remediation)

    return LearningPlan(
        learner_id=profile.learner_id,
        days=days,
        rationale=rationale,
        target_concepts=target_concepts,
        risk_notes=risk_notes,
    )


def _build_activities(concept_ids: list[str], day: int) -> list[str]:
    activities = []
    if day > 1:
        activities.append("复习昨日内容（10分钟）")
    for cid in concept_ids:
        concept = CONCEPT_MAP.get(cid)
        name = concept.name if concept else cid
        activities.append(f"学习：{name}（15分钟）")
        activities.append(f"练习：{name} 相关题目（15分钟）")
    activities.append("反思与总结（5分钟）")
    return activities


def _build_rationale(profile: LearnerProfile, is_zero_basis: bool, remediation: list[str]) -> str:
    parts = [f"根据学习者 {profile.name or '同学'} 的目标「{profile.goal}」"]
    if is_zero_basis:
        parts.append("从零基础出发，先掌握环境配置和基本输入输出")
    if remediation:
        parts.append(f"优先补强薄弱知识点：{', '.join(remediation)}")
    parts.append(f"每周学习时间约 {profile.weekly_minutes} 分钟，按此节奏安排进度")
    return "，".join(parts) + "。"
