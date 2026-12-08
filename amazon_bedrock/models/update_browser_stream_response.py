from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .browser_session_stream import BrowserSessionStream, BrowserSessionStreamDict


class UpdateBrowserStreamResponse(SdkBaseModel):
    browser_identifier: str = Field(alias="browserIdentifier")
    """The identifier of the browser."""

    session_id: str = Field(alias="sessionId")
    """The identifier of the browser session."""

    streams: BrowserSessionStream
    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the browser stream was updated."""


class UpdateBrowserStreamResponseDict(TypedDict):
    browser_identifier: str
    session_id: str
    streams: BrowserSessionStreamDict
    updated_at: RFC3339DateTime
