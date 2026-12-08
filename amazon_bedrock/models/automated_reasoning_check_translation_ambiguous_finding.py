from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_check_scenario import AutomatedReasoningCheckScenario, AutomatedReasoningCheckScenarioDict
from .automated_reasoning_check_translation_option import (
    AutomatedReasoningCheckTranslationOption,
    AutomatedReasoningCheckTranslationOptionDict,
)


class AutomatedReasoningCheckTranslationAmbiguousFinding(SdkBaseModel):
    options: Optional[list[AutomatedReasoningCheckTranslationOption]] = UNSET
    """Different logical interpretations that were detected during translation of the input."""

    difference_scenarios: Optional[list[AutomatedReasoningCheckScenario]] = Field(
        default=UNSET, alias="differenceScenarios"
    )
    """Scenarios showing how the different translation options differ in meaning."""


class AutomatedReasoningCheckTranslationAmbiguousFindingDict(TypedDict):
    options: NotRequired[list[AutomatedReasoningCheckTranslationOptionDict]]
    difference_scenarios: NotRequired[list[AutomatedReasoningCheckScenarioDict]]
