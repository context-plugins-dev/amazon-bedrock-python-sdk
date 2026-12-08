from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_automated_reasoning_statement import (
    GuardrailAutomatedReasoningStatement,
    GuardrailAutomatedReasoningStatementDict,
)


class GuardrailAutomatedReasoningScenario(SdkBaseModel):
    statements: Optional[list[GuardrailAutomatedReasoningStatement]] = UNSET
    """List of logical assignments and statements that define this scenario."""


class GuardrailAutomatedReasoningScenarioDict(TypedDict):
    statements: NotRequired[list[GuardrailAutomatedReasoningStatementDict]]
