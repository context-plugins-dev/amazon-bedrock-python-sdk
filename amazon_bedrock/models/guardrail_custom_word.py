from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_guardrail_custom_word import ActionGuardrailCustomWordOrStr


class GuardrailCustomWord(SdkBaseModel):
    match: str
    """The match for the custom word."""

    action: ActionGuardrailCustomWordOrStr
    """The action for the custom word."""

    detected: Optional[bool] = UNSET
    """Indicates whether custom word content that breaches the guardrail configuration is detected."""


class GuardrailCustomWordDict(TypedDict):
    match: str
    action: ActionGuardrailCustomWordOrStr
    detected: NotRequired[bool]
