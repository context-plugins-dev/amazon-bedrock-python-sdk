from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Oauth2AuthorizationServerMetadata(SdkBaseModel):
    issuer: str
    """The issuer URL for the OAuth2 authorization server."""

    authorization_endpoint: str = Field(alias="authorizationEndpoint")
    """The authorization endpoint URL for the OAuth2 authorization server."""

    token_endpoint: str = Field(alias="tokenEndpoint")
    """The token endpoint URL for the OAuth2 authorization server."""

    response_types: Optional[list[str]] = Field(default=UNSET, alias="responseTypes")
    """The supported response types for the OAuth2 authorization server."""

    token_endpoint_auth_methods: Optional[list[str]] = Field(default=UNSET, alias="tokenEndpointAuthMethods")
    """The authentication methods supported by the token endpoint. This specifies how clients can authenticate when
    requesting tokens from the authorization server."""


class Oauth2AuthorizationServerMetadataDict(TypedDict):
    issuer: str
    authorization_endpoint: str
    token_endpoint: str
    response_types: NotRequired[list[str]]
    token_endpoint_auth_methods: NotRequired[list[str]]
