from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_guardrail_automated_reasoning_logic_warning import TypeGuardrailAutomatedReasoningLogicWarningOrStr
from .guardrail_automated_reasoning_statement import (
    GuardrailAutomatedReasoningStatement,
    GuardrailAutomatedReasoningStatementDict,
)


class GuardrailAutomatedReasoningLogicWarning(SdkBaseModel):
    type_: Optional[TypeGuardrailAutomatedReasoningLogicWarningOrStr] = Field(default=UNSET, alias="type")
    """The category of the detected logical issue, such as statements that are always true or always false."""

    premises: Optional[list[GuardrailAutomatedReasoningStatement]] = UNSET
    """The logical statements that serve as premises under which the claims are validated."""

    claims: Optional[list[GuardrailAutomatedReasoningStatement]] = UNSET
    """The logical statements that are validated while assuming the policy and premises."""


class GuardrailAutomatedReasoningLogicWarningDict(TypedDict):
    type_: NotRequired[TypeGuardrailAutomatedReasoningLogicWarningOrStr]
    premises: NotRequired[list[GuardrailAutomatedReasoningStatementDict]]
    claims: NotRequired[list[GuardrailAutomatedReasoningStatementDict]]
