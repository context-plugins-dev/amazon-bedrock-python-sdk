from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .content_delta_event import ContentDeltaEvent, ContentDeltaEventDict
from .content_stop_event import ContentStopEvent, ContentStopEventDict


class ResponseChunk(SdkBaseModel):
    content_start: Optional[dict[str, Any]] = Field(default=UNSET, alias="contentStart")
    content_delta: Optional[ContentDeltaEvent] = Field(default=UNSET, alias="contentDelta")
    content_stop: Optional[ContentStopEvent] = Field(default=UNSET, alias="contentStop")


class ResponseChunkDict(TypedDict):
    content_start: NotRequired[dict[str, Any]]
    content_delta: NotRequired[ContentDeltaEventDict]
    content_stop: NotRequired[ContentStopEventDict]
