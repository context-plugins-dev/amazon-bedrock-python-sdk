from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_logic_statement import AutomatedReasoningLogicStatement, AutomatedReasoningLogicStatementDict


class AutomatedReasoningCheckScenario(SdkBaseModel):
    statements: Optional[list[AutomatedReasoningLogicStatement]] = UNSET
    """List of logical assignments and statements that define this scenario."""


class AutomatedReasoningCheckScenarioDict(TypedDict):
    statements: NotRequired[list[AutomatedReasoningLogicStatementDict]]
