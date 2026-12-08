from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.category_guardrail_checks_prompt_attack_result_entry import (
    CategoryGuardrailChecksPromptAttackResultEntryOrStr,
)


class GuardrailChecksPromptAttackResultEntry(SdkBaseModel):
    category: CategoryGuardrailChecksPromptAttackResultEntryOrStr
    """The prompt attack category that was evaluated."""

    severity_score: float = Field(alias="severityScore")
    """The severity score for the category, ranging from 0.0 to 1.0. Higher values indicate greater severity."""


class GuardrailChecksPromptAttackResultEntryDict(TypedDict):
    category: CategoryGuardrailChecksPromptAttackResultEntryOrStr
    severity_score: float
