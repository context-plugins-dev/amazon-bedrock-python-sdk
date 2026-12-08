from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .message import Message, MessageDict


class ConverseOutput(SdkBaseModel):
    """Exactly one member is set."""

    message: Optional[Message] = UNSET


class ConverseOutputDict(TypedDict):
    message: NotRequired[MessageDict]
