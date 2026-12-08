from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate_configuration import CertificateConfiguration, CertificateConfigurationDict
from .enums.client_authentication_method import ClientAuthenticationMethodOrStr
from .oauth2_discovery import Oauth2Discovery, Oauth2DiscoveryDict
from .on_behalf_of_token_exchange_config_type import (
    OnBehalfOfTokenExchangeConfigType,
    OnBehalfOfTokenExchangeConfigTypeDict,
)
from .private_endpoint import PrivateEndpoint, PrivateEndpointDict
from .private_endpoint_override import PrivateEndpointOverride, PrivateEndpointOverrideDict
from .private_key_jwt_config import PrivateKeyJwtConfig, PrivateKeyJwtConfigDict


class CustomOauth2ProviderConfigOutput(SdkBaseModel):
    oauth_discovery: Oauth2Discovery = Field(alias="oauthDiscovery")
    """Exactly one member is set."""

    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    """The client ID for the custom OAuth2 provider."""

    on_behalf_of_token_exchange_config: Optional[OnBehalfOfTokenExchangeConfigType] = Field(
        default=UNSET, alias="onBehalfOfTokenExchangeConfig"
    )
    client_authentication_method: Optional[ClientAuthenticationMethodOrStr] = Field(
        default=UNSET, alias="clientAuthenticationMethod"
    )
    """The client authentication method used when authenticating with the token endpoint."""

    private_endpoint: Optional[PrivateEndpoint] = Field(default=UNSET, alias="privateEndpoint")
    """Exactly one member is set."""

    private_endpoint_overrides: Optional[list[PrivateEndpointOverride]] = Field(
        default=UNSET, alias="privateEndpointOverrides"
    )
    """The private endpoint overrides for the custom OAuth2 provider configuration."""

    certificate_configurations: Optional[list[CertificateConfiguration]] = Field(
        default=UNSET, alias="certificateConfigurations"
    )
    """The private certificate authority (CA) configurations for the identity provider. Use this to have AgentCore
    Identity trust a private CA when establishing TLS connections to identity provider endpoints. You can specify only
    one certificate authority configuration in this list. Provide the certificate by reference to an Amazon S3 object or
    an Amazon Web Services Secrets Manager secret. You can use this only together with privateEndpoint."""

    private_key_jwt_config: Optional[PrivateKeyJwtConfig] = Field(default=UNSET, alias="privateKeyJwtConfig")


class CustomOauth2ProviderConfigOutputDict(TypedDict):
    oauth_discovery: Oauth2DiscoveryDict
    client_id: NotRequired[str]
    on_behalf_of_token_exchange_config: NotRequired[OnBehalfOfTokenExchangeConfigTypeDict]
    client_authentication_method: NotRequired[ClientAuthenticationMethodOrStr]
    private_endpoint: NotRequired[PrivateEndpointDict]
    private_endpoint_overrides: NotRequired[list[PrivateEndpointOverrideDict]]
    certificate_configurations: NotRequired[list[CertificateConfigurationDict]]
    private_key_jwt_config: NotRequired[PrivateKeyJwtConfigDict]
