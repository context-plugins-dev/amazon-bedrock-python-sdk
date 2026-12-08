from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.grant_type_amazon_bedrock_operations_api import GrantTypeAmazonBedrockOperationsApiOrStr


class BedrockAgentcoreControlOAuthCredentialProvider(SdkBaseModel):
    provider_arn: str = Field(alias="providerArn")
    """The Amazon Resource Name (ARN) of the OAuth credential provider. This ARN identifies the provider in Amazon Web
    Services."""

    scopes: list[str]
    """The OAuth scopes for the credential provider. These scopes define the level of access requested from the OAuth
    provider."""

    custom_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="customParameters")
    """The custom parameters for the OAuth credential provider. These parameters provide additional configuration for
    the OAuth authentication process."""

    grant_type: Optional[GrantTypeAmazonBedrockOperationsApiOrStr] = Field(default=UNSET, alias="grantType")
    """Specifies the kind of credentials to use for authorization: CLIENT_CREDENTIALS - Authorization with a client ID
    and secret. AUTHORIZATION_CODE - Authorization with a token that is specific to an individual end user.
    TOKEN_EXCHANGE - Authorization using on-behalf-of token exchange. An inbound user token is exchanged for a
    downstream access token scoped to the target audience."""

    default_return_url: Optional[str] = Field(default=UNSET, alias="defaultReturnUrl")
    """The URL where the end user's browser is redirected after obtaining the authorization code. Generally points to
    the customer's application."""


class BedrockAgentcoreControlOAuthCredentialProviderDict(TypedDict):
    provider_arn: str
    scopes: list[str]
    custom_parameters: NotRequired[dict[str, str]]
    grant_type: NotRequired[GrantTypeAmazonBedrockOperationsApiOrStr]
    default_return_url: NotRequired[str]
