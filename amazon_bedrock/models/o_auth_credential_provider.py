from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.grant_type import GrantTypeOrStr


class OAuthCredentialProvider(SdkBaseModel):
    provider_arn: str = Field(alias="providerArn")
    """The ARN of the OAuth 2.0 credential provider in AgentCore Identity."""

    scopes: list[str]
    """The OAuth 2.0 scopes to request when obtaining an access token."""

    custom_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="customParameters")
    """Additional custom parameters to include in the OAuth 2.0 token request."""

    grant_type: Optional[GrantTypeOrStr] = Field(default=UNSET, alias="grantType")
    """The OAuth 2.0 grant type to use for authentication."""

    default_return_url: Optional[str] = Field(default=UNSET, alias="defaultReturnUrl")
    """The default return URL for the OAuth 2.0 authorization flow."""


class OAuthCredentialProviderDict(TypedDict):
    provider_arn: str
    scopes: list[str]
    custom_parameters: NotRequired[dict[str, str]]
    grant_type: NotRequired[GrantTypeOrStr]
    default_return_url: NotRequired[str]
