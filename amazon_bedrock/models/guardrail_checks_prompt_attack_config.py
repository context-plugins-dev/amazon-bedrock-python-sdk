from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .guardrail_checks_prompt_attack_category_config import (
    GuardrailChecksPromptAttackCategoryConfig,
    GuardrailChecksPromptAttackCategoryConfigDict,
)


class GuardrailChecksPromptAttackConfig(SdkBaseModel):
    categories: list[GuardrailChecksPromptAttackCategoryConfig]
    """The prompt attack categories to evaluate."""


class GuardrailChecksPromptAttackConfigDict(TypedDict):
    categories: list[GuardrailChecksPromptAttackCategoryConfigDict]
