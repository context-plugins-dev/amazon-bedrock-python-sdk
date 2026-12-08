from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .message_metadata import MessageMetadata, MessageMetadataDict


class ExtractionJobMessages(SdkBaseModel):
    """Exactly one member is set."""

    messages_list: Optional[list[MessageMetadata]] = Field(default=UNSET, alias="messagesList")
    """The list of messages that compose this extraction job."""


class ExtractionJobMessagesDict(TypedDict):
    messages_list: NotRequired[list[MessageMetadataDict]]
