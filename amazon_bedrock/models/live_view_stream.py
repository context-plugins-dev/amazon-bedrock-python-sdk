from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LiveViewStream(SdkBaseModel):
    stream_endpoint: Optional[str] = Field(default=UNSET, alias="streamEndpoint")
    """The endpoint URL for the live view stream. This URL is used to establish a connection to receive visual updates
    from the browser session."""


class LiveViewStreamDict(TypedDict):
    stream_endpoint: NotRequired[str]
