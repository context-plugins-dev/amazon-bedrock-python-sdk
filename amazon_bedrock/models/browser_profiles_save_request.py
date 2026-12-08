from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BrowserProfilesSaveRequest(SdkBaseModel):
    browser_identifier: str = Field(alias="browserIdentifier")
    """The unique identifier of the browser associated with the session from which to save the profile."""

    session_id: str = Field(alias="sessionId")
    """The unique identifier of the browser session from which to save the profile. The session must be active when
    saving the profile."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock AgentCore ignores the request, but does not return an error."""


class BrowserProfilesSaveRequestDict(TypedDict):
    browser_identifier: str
    session_id: str
    client_token: NotRequired[str]
