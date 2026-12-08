from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_automated_reasoning_logic_warning import (
    GuardrailAutomatedReasoningLogicWarning,
    GuardrailAutomatedReasoningLogicWarningDict,
)
from .guardrail_automated_reasoning_rule import GuardrailAutomatedReasoningRule, GuardrailAutomatedReasoningRuleDict
from .guardrail_automated_reasoning_scenario import (
    GuardrailAutomatedReasoningScenario,
    GuardrailAutomatedReasoningScenarioDict,
)
from .guardrail_automated_reasoning_translation import (
    GuardrailAutomatedReasoningTranslation,
    GuardrailAutomatedReasoningTranslationDict,
)


class GuardrailAutomatedReasoningValidFinding(SdkBaseModel):
    translation: Optional[GuardrailAutomatedReasoningTranslation] = UNSET
    claims_true_scenario: Optional[GuardrailAutomatedReasoningScenario] = Field(
        default=UNSET, alias="claimsTrueScenario"
    )
    supporting_rules: Optional[list[GuardrailAutomatedReasoningRule]] = Field(default=UNSET, alias="supportingRules")
    """The automated reasoning policy rules that support why this result is considered valid."""

    logic_warning: Optional[GuardrailAutomatedReasoningLogicWarning] = Field(default=UNSET, alias="logicWarning")


class GuardrailAutomatedReasoningValidFindingDict(TypedDict):
    translation: NotRequired[GuardrailAutomatedReasoningTranslationDict]
    claims_true_scenario: NotRequired[GuardrailAutomatedReasoningScenarioDict]
    supporting_rules: NotRequired[list[GuardrailAutomatedReasoningRuleDict]]
    logic_warning: NotRequired[GuardrailAutomatedReasoningLogicWarningDict]
