from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_check_translation import (
    AutomatedReasoningCheckTranslation,
    AutomatedReasoningCheckTranslationDict,
)


class AutomatedReasoningCheckTranslationOption(SdkBaseModel):
    translations: Optional[list[AutomatedReasoningCheckTranslation]] = UNSET
    """Different logical interpretations that were detected during translation of the input."""


class AutomatedReasoningCheckTranslationOptionDict(TypedDict):
    translations: NotRequired[list[AutomatedReasoningCheckTranslationDict]]
