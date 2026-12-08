from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class SaveBrowserSessionProfileResponse(SdkBaseModel):
    profile_identifier: str = Field(alias="profileIdentifier")
    """The unique identifier of the saved browser profile."""

    browser_identifier: str = Field(alias="browserIdentifier")
    """The unique identifier of the browser associated with the session from which the profile was saved."""

    session_id: str = Field(alias="sessionId")
    """The unique identifier of the browser session from which the profile was saved."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the browser profile was last updated. This value is in ISO 8601 format."""


class SaveBrowserSessionProfileResponseDict(TypedDict):
    profile_identifier: str
    browser_identifier: str
    session_id: str
    last_updated_at: RFC3339DateTime
