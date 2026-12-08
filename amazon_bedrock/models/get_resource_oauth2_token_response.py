from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.session_status import SessionStatusOrStr


class GetResourceOauth2TokenResponse(SdkBaseModel):
    authorization_url: Optional[str] = Field(default=UNSET, alias="authorizationUrl")
    """The URL to initiate the authorization process, provided when the access token requires user authorization."""

    access_token: Optional[str] = Field(default=UNSET, alias="accessToken")
    """The OAuth 2.0 access token to use."""

    session_uri: Optional[str] = Field(default=UNSET, alias="sessionUri")
    """Unique identifier for the user's authorization session for retrieving OAuth2 tokens. This matches the sessionId
    from the request and can be used to track the session state."""

    session_status: Optional[SessionStatusOrStr] = Field(default=UNSET, alias="sessionStatus")
    """Status indicating whether the user's authorization session is in progress or has failed. This helps determine the
    next steps in the OAuth2 authentication flow."""


class GetResourceOauth2TokenResponseDict(TypedDict):
    authorization_url: NotRequired[str]
    access_token: NotRequired[str]
    session_uri: NotRequired[str]
    session_status: NotRequired[SessionStatusOrStr]
