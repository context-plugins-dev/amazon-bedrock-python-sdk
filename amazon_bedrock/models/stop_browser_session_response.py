from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class StopBrowserSessionResponse(SdkBaseModel):
    browser_identifier: str = Field(alias="browserIdentifier")
    """The identifier of the browser."""

    session_id: str = Field(alias="sessionId")
    """The identifier of the browser session."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The time at which the browser session was last updated."""


class StopBrowserSessionResponseDict(TypedDict):
    browser_identifier: str
    session_id: str
    last_updated_at: RFC3339DateTime
