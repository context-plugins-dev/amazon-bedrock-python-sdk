from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_update import StreamUpdate, StreamUpdateDict


class BrowsersSessionsStreamsUpdateRequest(SdkBaseModel):
    stream_update: StreamUpdate = Field(alias="streamUpdate")
    """Exactly one member is set."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error."""


class BrowsersSessionsStreamsUpdateRequestDict(TypedDict):
    stream_update: StreamUpdateDict
    client_token: NotRequired[str]
