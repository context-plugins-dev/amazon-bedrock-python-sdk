from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .browser_session_stream import BrowserSessionStream, BrowserSessionStreamDict


class StartBrowserSessionResponse(SdkBaseModel):
    browser_identifier: str = Field(alias="browserIdentifier")
    """The identifier of the browser."""

    session_id: str = Field(alias="sessionId")
    """The unique identifier of the created browser session."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the browser session was created."""

    streams: Optional[BrowserSessionStream] = UNSET


class StartBrowserSessionResponseDict(TypedDict):
    browser_identifier: str
    session_id: str
    created_at: RFC3339DateTime
    streams: NotRequired[BrowserSessionStreamDict]
