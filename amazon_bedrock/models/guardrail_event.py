from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_guardrail_event import ActionGuardrailEventOrStr


class GuardrailEvent(SdkBaseModel):
    action: Optional[ActionGuardrailEventOrStr] = UNSET
    """The guardrail action."""


class GuardrailEventDict(TypedDict):
    action: NotRequired[ActionGuardrailEventOrStr]
