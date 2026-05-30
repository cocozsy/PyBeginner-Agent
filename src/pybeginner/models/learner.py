from __future__ import annotations
from datetime import datetime, timezone
from typing import Optional
from pydantic import BaseModel, Field


class Concept(BaseModel):
    id: str
    name: str
    description: str
    prerequisites: list[str] = Field(default_factory=list)
    level: int
    tags: list[str] = Field(default_factory=list)


class LearnerProfile(BaseModel):
    learner_id: str
    name: Optional[str] = None
    goal: str
    weekly_minutes: int
    prior_experience: str
    preferred_style: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class KnowledgeState(BaseModel):
    learner_id: str
    concept_id: str
    mastery: float = 0.0
    confidence: float = 0.1
    evidence_count: int = 0
    recent_error_types: list[str] = Field(default_factory=list)
    last_practiced_at: Optional[datetime] = None
