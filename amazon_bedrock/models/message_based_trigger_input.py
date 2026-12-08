from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MessageBasedTriggerInput(SdkBaseModel):
    message_count: Optional[int] = Field(default=UNSET, alias="messageCount")
    """The number of messages that trigger memory processing."""


class MessageBasedTriggerInputDict(TypedDict):
    message_count: NotRequired[int]
