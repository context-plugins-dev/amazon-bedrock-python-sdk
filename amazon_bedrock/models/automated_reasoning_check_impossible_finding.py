from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_check_logic_warning import (
    AutomatedReasoningCheckLogicWarning,
    AutomatedReasoningCheckLogicWarningDict,
)
from .automated_reasoning_check_rule import AutomatedReasoningCheckRule, AutomatedReasoningCheckRuleDict
from .automated_reasoning_check_translation import (
    AutomatedReasoningCheckTranslation,
    AutomatedReasoningCheckTranslationDict,
)


class AutomatedReasoningCheckImpossibleFinding(SdkBaseModel):
    translation: Optional[AutomatedReasoningCheckTranslation] = UNSET
    contradicting_rules: Optional[list[AutomatedReasoningCheckRule]] = Field(default=UNSET, alias="contradictingRules")
    """The automated reasoning policy rules that contradict the claims and/or premises in the input."""

    logic_warning: Optional[AutomatedReasoningCheckLogicWarning] = Field(default=UNSET, alias="logicWarning")


class AutomatedReasoningCheckImpossibleFindingDict(TypedDict):
    translation: NotRequired[AutomatedReasoningCheckTranslationDict]
    contradicting_rules: NotRequired[list[AutomatedReasoningCheckRuleDict]]
    logic_warning: NotRequired[AutomatedReasoningCheckLogicWarningDict]
