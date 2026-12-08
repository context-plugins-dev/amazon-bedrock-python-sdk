from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .guardrail_checks_prompt_attack_result_entry import (
    GuardrailChecksPromptAttackResultEntry,
    GuardrailChecksPromptAttackResultEntryDict,
)


class GuardrailChecksPromptAttackResult(SdkBaseModel):
    results: list[GuardrailChecksPromptAttackResultEntry]
    """The per-category prompt attack results."""


class GuardrailChecksPromptAttackResultDict(TypedDict):
    results: list[GuardrailChecksPromptAttackResultEntryDict]
