from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_automated_reasoning_logic_warning import (
    GuardrailAutomatedReasoningLogicWarning,
    GuardrailAutomatedReasoningLogicWarningDict,
)
from .guardrail_automated_reasoning_rule import GuardrailAutomatedReasoningRule, GuardrailAutomatedReasoningRuleDict
from .guardrail_automated_reasoning_translation import (
    GuardrailAutomatedReasoningTranslation,
    GuardrailAutomatedReasoningTranslationDict,
)


class GuardrailAutomatedReasoningInvalidFinding(SdkBaseModel):
    translation: Optional[GuardrailAutomatedReasoningTranslation] = UNSET
    contradicting_rules: Optional[list[GuardrailAutomatedReasoningRule]] = Field(
        default=UNSET, alias="contradictingRules"
    )
    """The automated reasoning policy rules that contradict the claims in the input."""

    logic_warning: Optional[GuardrailAutomatedReasoningLogicWarning] = Field(default=UNSET, alias="logicWarning")


class GuardrailAutomatedReasoningInvalidFindingDict(TypedDict):
    translation: NotRequired[GuardrailAutomatedReasoningTranslationDict]
    contradicting_rules: NotRequired[list[GuardrailAutomatedReasoningRuleDict]]
    logic_warning: NotRequired[GuardrailAutomatedReasoningLogicWarningDict]
