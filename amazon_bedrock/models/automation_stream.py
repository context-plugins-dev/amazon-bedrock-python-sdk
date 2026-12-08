from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.stream_status import StreamStatusOrStr


class AutomationStream(SdkBaseModel):
    stream_endpoint: str = Field(alias="streamEndpoint")
    """The endpoint URL for the automation stream. This URL is used to establish a WebSocket connection to the stream
    for sending commands and receiving responses."""

    stream_status: StreamStatusOrStr = Field(alias="streamStatus")
    """The current status of the automation stream. This indicates whether the stream is available for use. Possible
    values include ACTIVE, CONNECTING, and DISCONNECTED."""


class AutomationStreamDict(TypedDict):
    stream_endpoint: str
    stream_status: StreamStatusOrStr
