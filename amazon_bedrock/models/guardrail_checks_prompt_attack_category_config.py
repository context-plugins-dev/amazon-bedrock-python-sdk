from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.category_guardrail_checks_prompt_attack_category_config import (
    CategoryGuardrailChecksPromptAttackCategoryConfigOrStr,
)


class GuardrailChecksPromptAttackCategoryConfig(SdkBaseModel):
    category: CategoryGuardrailChecksPromptAttackCategoryConfigOrStr
    """The prompt attack category to evaluate."""


class GuardrailChecksPromptAttackCategoryConfigDict(TypedDict):
    category: CategoryGuardrailChecksPromptAttackCategoryConfigOrStr
