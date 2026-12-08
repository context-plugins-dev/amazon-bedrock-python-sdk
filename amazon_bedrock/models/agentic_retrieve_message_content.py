from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgenticRetrieveMessageContent(SdkBaseModel):
    text: Optional[str] = UNSET
    """The text content of the message."""


class AgenticRetrieveMessageContentDict(TypedDict):
    text: NotRequired[str]
