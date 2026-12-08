from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OAuth2AuthorizationData(SdkBaseModel):
    authorization_url: str = Field(alias="authorizationUrl")
    """The URL to initiate the authorization process. This URL is provided when the OAuth2 access token requires user
    authorization."""

    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """The user identifier associated with the OAuth2 authorization session that is defined by AgentCore Gateway."""


class OAuth2AuthorizationDataDict(TypedDict):
    authorization_url: str
    user_id: NotRequired[str]
