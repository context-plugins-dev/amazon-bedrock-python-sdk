from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_guardrail_regex_filter import ActionGuardrailRegexFilterOrStr


class GuardrailRegexFilter(SdkBaseModel):
    name: Optional[str] = UNSET
    """The regex filter name."""

    match: Optional[str] = UNSET
    """The regesx filter match."""

    regex: Optional[str] = UNSET
    """The regex query."""

    action: ActionGuardrailRegexFilterOrStr
    """The region filter action."""

    detected: Optional[bool] = UNSET
    """Indicates whether custom regex entities that breach the guardrail configuration are detected."""


class GuardrailRegexFilterDict(TypedDict):
    name: NotRequired[str]
    match: NotRequired[str]
    regex: NotRequired[str]
    action: ActionGuardrailRegexFilterOrStr
    detected: NotRequired[bool]
