from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_automated_reasoning_scenario import (
    GuardrailAutomatedReasoningScenario,
    GuardrailAutomatedReasoningScenarioDict,
)
from .guardrail_automated_reasoning_translation_option import (
    GuardrailAutomatedReasoningTranslationOption,
    GuardrailAutomatedReasoningTranslationOptionDict,
)


class GuardrailAutomatedReasoningTranslationAmbiguousFinding(SdkBaseModel):
    options: Optional[list[GuardrailAutomatedReasoningTranslationOption]] = UNSET
    """Different logical interpretations that were detected during translation of the input."""

    difference_scenarios: Optional[list[GuardrailAutomatedReasoningScenario]] = Field(
        default=UNSET, alias="differenceScenarios"
    )
    """Scenarios showing how the different translation options differ in meaning."""


class GuardrailAutomatedReasoningTranslationAmbiguousFindingDict(TypedDict):
    options: NotRequired[list[GuardrailAutomatedReasoningTranslationOptionDict]]
    difference_scenarios: NotRequired[list[GuardrailAutomatedReasoningScenarioDict]]
