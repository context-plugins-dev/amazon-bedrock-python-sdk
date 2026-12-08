from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GuardrailAutomatedReasoningInputTextReference(SdkBaseModel):
    text: Optional[str] = UNSET
    """The specific text from the original input that this reference points to."""


class GuardrailAutomatedReasoningInputTextReferenceDict(TypedDict):
    text: NotRequired[str]
