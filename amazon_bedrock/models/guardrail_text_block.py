from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.qualifier import QualifierOrStr


class GuardrailTextBlock(SdkBaseModel):
    text: str
    """The input text details to be evaluated by the guardrail."""

    qualifiers: Optional[list[QualifierOrStr]] = UNSET
    """The qualifiers describing the text block."""


class GuardrailTextBlockDict(TypedDict):
    text: str
    qualifiers: NotRequired[list[QualifierOrStr]]
