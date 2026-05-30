from __future__ import annotations
from pydantic import BaseModel, Field


class Exercise(BaseModel):
    id: str
    title: str
    concept_ids: list[str]
    difficulty: int  # 1-5
    prompt: str
    starter_code: str = ""
    hidden_tests: list[str] = Field(default_factory=list)
    public_tests: list[str] = Field(default_factory=list)
    reference_solution: str = ""
    hints: list[str] = Field(default_factory=list)
    common_error_map: dict[str, list[str]] = Field(default_factory=dict)
