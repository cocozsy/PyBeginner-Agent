from __future__ import annotations
from datetime import datetime, timezone
from pydantic import BaseModel, Field


class PlanDay(BaseModel):
    day: int
    concept_ids: list[str]
    activities: list[str]
    estimated_minutes: int


class LearningPlan(BaseModel):
    learner_id: str
    days: list[PlanDay]
    rationale: str
    target_concepts: list[str]
    risk_notes: list[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class LearningReport(BaseModel):
    learner_id: str
    session_concepts: list[str]
    mastered_concepts: list[str]
    weak_concepts: list[str]
    error_patterns: list[str]
    next_steps: list[str]
    recommended_resources: list[str]
    review_exercises: list[str]
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
