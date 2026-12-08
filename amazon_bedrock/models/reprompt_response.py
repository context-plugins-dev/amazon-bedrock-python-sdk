from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source import SourceOrStr


class RepromptResponse(SdkBaseModel):
    text: Optional[str] = UNSET
    """The text reprompting the input."""

    source: Optional[SourceOrStr] = UNSET
    """Specifies what output is prompting the agent to reprompt the input."""


class RepromptResponseDict(TypedDict):
    text: NotRequired[str]
    source: NotRequired[SourceOrStr]
