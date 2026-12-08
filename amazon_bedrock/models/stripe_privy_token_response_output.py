from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StripePrivyTokenResponseOutput(SdkBaseModel):
    authorization_signature: Optional[str] = Field(default=UNSET, alias="authorizationSignature")
    """Base64-encoded ECDSA P-256 authorization signature (only present when includeAuthorizationSignature is true)."""

    request_expiry: Optional[int] = Field(default=UNSET, alias="requestExpiry")
    """Unix timestamp in milliseconds when the authorization signature expires."""

    app_id: str = Field(alias="appId")
    """The Privy app ID for the privy-app-id header."""

    basic_auth_token: str = Field(alias="basicAuthToken")
    """Base64-encoded Basic Auth token (appId:appSecret) for the Authorization header."""


class StripePrivyTokenResponseOutputDict(TypedDict):
    authorization_signature: NotRequired[str]
    request_expiry: NotRequired[int]
    app_id: str
    basic_auth_token: str
