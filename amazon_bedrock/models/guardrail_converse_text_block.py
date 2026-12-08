from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.qualifier import QualifierOrStr


class GuardrailConverseTextBlock(SdkBaseModel):
    text: str
    """The text that you want to guard."""

    qualifiers: Optional[list[QualifierOrStr]] = UNSET
    """The qualifier details for the guardrails contextual grounding filter."""


class GuardrailConverseTextBlockDict(TypedDict):
    text: str
    qualifiers: NotRequired[list[QualifierOrStr]]
