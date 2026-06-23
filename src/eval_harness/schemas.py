from typing import Any, Literal

from pydantic import BaseModel, Field, ValidationInfo, field_validator


class FormatRequirements(BaseModel):
    bullet_count: int | None = Field(default=None, ge=1)
    tone: str | None = None
    max_words: int | None = Field(default=None, ge=1)


class GoldenExample(BaseModel):
    id: str = Field(min_length=1)
    task_type: str = Field(min_length=1)
    input: str = Field(min_length=1)
    source_text: str = Field(min_length=1)
    reference_answer: str = Field(min_length=1)
    must_include_facts: list[str] = Field(min_length=1)
    must_not_include: list[str] = Field(default_factory=list)
    format_requirements: FormatRequirements = Field(default_factory=FormatRequirements)
    difficulty: Literal["easy", "medium", "hard"]
    tags: list[str] = Field(default_factory=list)

    @field_validator("must_include_facts", "must_not_include", "tags")
    @classmethod
    def reject_blank_items(cls, value: list[str], info: ValidationInfo) -> list[str]:
        if any(not item.strip() for item in value):
            raise ValueError(f"{info.field_name} cannot contain blank items")
        return value


class DeterministicScore(BaseModel):
    example_id: str
    model_name: str
    score: float = Field(ge=0.0, le=1.0)
    passed: bool
    required_facts_found: list[str]
    required_facts_missing: list[str]
    prohibited_claims_found: list[str]
    details: dict[str, Any] = Field(default_factory=dict)


class EvalResult(BaseModel):
    example_id: str
    task_type: str
    model_name: str
    output: str
    score: float = Field(ge=0.0, le=1.0)
    passed: bool
    required_facts_found: list[str]
    required_facts_missing: list[str]
    prohibited_claims_found: list[str]
    metadata: dict[str, Any] = Field(default_factory=dict)

