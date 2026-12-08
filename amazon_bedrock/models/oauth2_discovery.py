from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .oauth2_authorization_server_metadata import (
    Oauth2AuthorizationServerMetadata,
    Oauth2AuthorizationServerMetadataDict,
)


class Oauth2Discovery(SdkBaseModel):
    """Exactly one member is set."""

    discovery_url: Optional[str] = Field(default=UNSET, alias="discoveryUrl")
    """The discovery URL for the OAuth2 provider."""

    authorization_server_metadata: Optional[Oauth2AuthorizationServerMetadata] = Field(
        default=UNSET, alias="authorizationServerMetadata"
    )


class Oauth2DiscoveryDict(TypedDict):
    discovery_url: NotRequired[str]
    authorization_server_metadata: NotRequired[Oauth2AuthorizationServerMetadataDict]
