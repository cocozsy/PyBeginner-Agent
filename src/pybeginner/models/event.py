from __future__ import annotations
from datetime import datetime, timezone
from pydantic import BaseModel, Field
import uuid


class LearningEvent(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    learner_id: str
    event_type: str
    concept_ids: list[str] = Field(default_factory=list)
    payload: dict = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
