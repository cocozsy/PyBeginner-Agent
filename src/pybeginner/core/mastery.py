from __future__ import annotations
from pybeginner.models.learner import KnowledgeState
from datetime import datetime, timezone


def clamp(value: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, value))


def update_mastery_correct(state: KnowledgeState, used_hint: bool) -> KnowledgeState:
    delta = 0.08 if used_hint else 0.15
    return state.model_copy(update={
        "mastery": clamp(state.mastery + delta, 0.0, 1.0),
        "confidence": clamp(state.confidence + 0.1, 0.0, 1.0),
        "evidence_count": state.evidence_count + 1,
        "last_practiced_at": datetime.now(timezone.utc),
    })


def update_mastery_wrong(state: KnowledgeState, error_type: str | None = None) -> KnowledgeState:
    recent_errors = list(state.recent_error_types)
    if error_type:
        recent_errors.append(error_type)
        if len(recent_errors) > 10:
            recent_errors = recent_errors[-10:]

    repeated = error_type and recent_errors.count(error_type) >= 3
    confidence_delta = -0.05 if repeated else 0.05

    return state.model_copy(update={
        "confidence": clamp(state.confidence + confidence_delta, 0.0, 1.0),
        "evidence_count": state.evidence_count + 1,
        "recent_error_types": recent_errors,
        "last_practiced_at": datetime.now(timezone.utc),
    })


def update_mastery_diagnostic_correct(state: KnowledgeState) -> KnowledgeState:
    delta = 0.20
    return state.model_copy(update={
        "mastery": clamp(state.mastery + delta, 0.0, 1.0),
        "confidence": clamp(state.confidence + 0.1, 0.0, 1.0),
        "evidence_count": state.evidence_count + 1,
    })


def update_mastery_diagnostic_wrong(state: KnowledgeState) -> KnowledgeState:
    return state.model_copy(update={
        "confidence": clamp(state.confidence + 0.05, 0.0, 1.0),
        "evidence_count": state.evidence_count + 1,
    })


def is_weak(state: KnowledgeState, threshold: float = 0.4) -> bool:
    return state.mastery < threshold
