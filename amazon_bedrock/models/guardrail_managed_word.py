from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_guardrail_managed_word import ActionGuardrailManagedWordOrStr


class GuardrailManagedWord(SdkBaseModel):
    match: str
    """The match for the managed word."""

    type_: Literal["PROFANITY"] = Field(default="PROFANITY", alias="type")
    """The type for the managed word."""

    action: ActionGuardrailManagedWordOrStr
    """The action for the managed word."""

    detected: Optional[bool] = UNSET
    """Indicates whether managed word content that breaches the guardrail configuration is detected."""


class GuardrailManagedWordDict(TypedDict):
    match: str
    type_: Literal["PROFANITY"]
    action: ActionGuardrailManagedWordOrStr
    detected: NotRequired[bool]
