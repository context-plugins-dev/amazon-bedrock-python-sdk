from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_automated_reasoning_translation import (
    GuardrailAutomatedReasoningTranslation,
    GuardrailAutomatedReasoningTranslationDict,
)


class GuardrailAutomatedReasoningTranslationOption(SdkBaseModel):
    translations: Optional[list[GuardrailAutomatedReasoningTranslation]] = UNSET
    """Example translations that provide this possible interpretation of the input."""


class GuardrailAutomatedReasoningTranslationOptionDict(TypedDict):
    translations: NotRequired[list[GuardrailAutomatedReasoningTranslationDict]]
