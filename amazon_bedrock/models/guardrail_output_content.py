from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GuardrailOutputContent(SdkBaseModel):
    text: Optional[str] = UNSET
    """The specific text for the output content produced by the guardrail."""


class GuardrailOutputContentDict(TypedDict):
    text: NotRequired[str]
