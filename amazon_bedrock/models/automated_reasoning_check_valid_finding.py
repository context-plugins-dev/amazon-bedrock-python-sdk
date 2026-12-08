from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_check_logic_warning import (
    AutomatedReasoningCheckLogicWarning,
    AutomatedReasoningCheckLogicWarningDict,
)
from .automated_reasoning_check_rule import AutomatedReasoningCheckRule, AutomatedReasoningCheckRuleDict
from .automated_reasoning_check_scenario import AutomatedReasoningCheckScenario, AutomatedReasoningCheckScenarioDict
from .automated_reasoning_check_translation import (
    AutomatedReasoningCheckTranslation,
    AutomatedReasoningCheckTranslationDict,
)


class AutomatedReasoningCheckValidFinding(SdkBaseModel):
    translation: Optional[AutomatedReasoningCheckTranslation] = UNSET
    claims_true_scenario: Optional[AutomatedReasoningCheckScenario] = Field(default=UNSET, alias="claimsTrueScenario")
    supporting_rules: Optional[list[AutomatedReasoningCheckRule]] = Field(default=UNSET, alias="supportingRules")
    """The automated reasoning policy rules that support why this result is considered valid."""

    logic_warning: Optional[AutomatedReasoningCheckLogicWarning] = Field(default=UNSET, alias="logicWarning")


class AutomatedReasoningCheckValidFindingDict(TypedDict):
    translation: NotRequired[AutomatedReasoningCheckTranslationDict]
    claims_true_scenario: NotRequired[AutomatedReasoningCheckScenarioDict]
    supporting_rules: NotRequired[list[AutomatedReasoningCheckRuleDict]]
    logic_warning: NotRequired[AutomatedReasoningCheckLogicWarningDict]
