from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_automated_reasoning_logic_warning import (
    GuardrailAutomatedReasoningLogicWarning,
    GuardrailAutomatedReasoningLogicWarningDict,
)
from .guardrail_automated_reasoning_scenario import (
    GuardrailAutomatedReasoningScenario,
    GuardrailAutomatedReasoningScenarioDict,
)
from .guardrail_automated_reasoning_translation import (
    GuardrailAutomatedReasoningTranslation,
    GuardrailAutomatedReasoningTranslationDict,
)


class GuardrailAutomatedReasoningSatisfiableFinding(SdkBaseModel):
    translation: Optional[GuardrailAutomatedReasoningTranslation] = UNSET
    claims_true_scenario: Optional[GuardrailAutomatedReasoningScenario] = Field(
        default=UNSET, alias="claimsTrueScenario"
    )
    claims_false_scenario: Optional[GuardrailAutomatedReasoningScenario] = Field(
        default=UNSET, alias="claimsFalseScenario"
    )
    logic_warning: Optional[GuardrailAutomatedReasoningLogicWarning] = Field(default=UNSET, alias="logicWarning")


class GuardrailAutomatedReasoningSatisfiableFindingDict(TypedDict):
    translation: NotRequired[GuardrailAutomatedReasoningTranslationDict]
    claims_true_scenario: NotRequired[GuardrailAutomatedReasoningScenarioDict]
    claims_false_scenario: NotRequired[GuardrailAutomatedReasoningScenarioDict]
    logic_warning: NotRequired[GuardrailAutomatedReasoningLogicWarningDict]
