from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .oauth2_discovery import Oauth2Discovery, Oauth2DiscoveryDict


class IncludedOauth2ProviderConfigOutput(SdkBaseModel):
    oauth_discovery: Oauth2Discovery = Field(alias="oauthDiscovery")
    """Exactly one member is set."""

    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    """The client ID for the supported OAuth2 provider."""


class IncludedOauth2ProviderConfigOutputDict(TypedDict):
    oauth_discovery: Oauth2DiscoveryDict
    client_id: NotRequired[str]
