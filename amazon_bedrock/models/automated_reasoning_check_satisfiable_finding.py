from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_check_logic_warning import (
    AutomatedReasoningCheckLogicWarning,
    AutomatedReasoningCheckLogicWarningDict,
)
from .automated_reasoning_check_scenario import AutomatedReasoningCheckScenario, AutomatedReasoningCheckScenarioDict
from .automated_reasoning_check_translation import (
    AutomatedReasoningCheckTranslation,
    AutomatedReasoningCheckTranslationDict,
)


class AutomatedReasoningCheckSatisfiableFinding(SdkBaseModel):
    translation: Optional[AutomatedReasoningCheckTranslation] = UNSET
    claims_true_scenario: Optional[AutomatedReasoningCheckScenario] = Field(default=UNSET, alias="claimsTrueScenario")
    claims_false_scenario: Optional[AutomatedReasoningCheckScenario] = Field(default=UNSET, alias="claimsFalseScenario")
    logic_warning: Optional[AutomatedReasoningCheckLogicWarning] = Field(default=UNSET, alias="logicWarning")


class AutomatedReasoningCheckSatisfiableFindingDict(TypedDict):
    translation: NotRequired[AutomatedReasoningCheckTranslationDict]
    claims_true_scenario: NotRequired[AutomatedReasoningCheckScenarioDict]
    claims_false_scenario: NotRequired[AutomatedReasoningCheckScenarioDict]
    logic_warning: NotRequired[AutomatedReasoningCheckLogicWarningDict]
