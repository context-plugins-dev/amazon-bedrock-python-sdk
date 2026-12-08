from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MessageMetadata(SdkBaseModel):
    event_id: str = Field(alias="eventId")
    """The identifier of the event associated with this message."""

    message_index: int = Field(alias="messageIndex")
    """The position of this message within that event’s ordered list of messages."""


class MessageMetadataDict(TypedDict):
    event_id: str
    message_index: int
