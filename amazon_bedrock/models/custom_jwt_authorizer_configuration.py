from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .allowed_workload_configuration import AllowedWorkloadConfiguration, AllowedWorkloadConfigurationDict
from .certificate_configuration import CertificateConfiguration, CertificateConfigurationDict
from .custom_claim_validation_type import CustomClaimValidationType, CustomClaimValidationTypeDict
from .private_endpoint import PrivateEndpoint, PrivateEndpointDict
from .private_endpoint_override import PrivateEndpointOverride, PrivateEndpointOverrideDict


class CustomJwtAuthorizerConfiguration(SdkBaseModel):
    discovery_url: str = Field(alias="discoveryUrl")
    """This URL is used to fetch OpenID Connect configuration or authorization server metadata for validating incoming
    tokens."""

    allowed_audience: Optional[list[str]] = Field(default=UNSET, alias="allowedAudience")
    """Represents individual audience values that are validated in the incoming JWT token validation process."""

    allowed_clients: Optional[list[str]] = Field(default=UNSET, alias="allowedClients")
    """Represents individual client IDs that are validated in the incoming JWT token validation process."""

    allowed_scopes: Optional[list[str]] = Field(default=UNSET, alias="allowedScopes")
    """An array of scopes that are allowed to access the token."""

    advertised_scope_mapping: Optional[dict[str, str]] = Field(default=UNSET, alias="advertisedScopeMapping")
    """A map that associates each scope in allowedScopes with a corresponding advertised scope value. The advertised
    scope appears in OAuth protected resource metadata and WWW-Authenticate response headers. Use this parameter when
    the scope that clients request from your identity provider differs from the scope in the validated token. Each key
    is a scope from allowedScopes that the service uses for token validation. Each value is the corresponding scope that
    the service advertises to clients. Scopes without a mapping entry appear unchanged to clients."""

    custom_claims: Optional[list[CustomClaimValidationType]] = Field(default=UNSET, alias="customClaims")
    """An array of objects that define a custom claim validation name, value, and operation"""

    private_endpoint: Optional[PrivateEndpoint] = Field(default=UNSET, alias="privateEndpoint")
    """Exactly one member is set."""

    private_endpoint_overrides: Optional[list[PrivateEndpointOverride]] = Field(
        default=UNSET, alias="privateEndpointOverrides"
    )
    """The private endpoint overrides for the custom JWT authorizer configuration."""

    certificate_configurations: Optional[list[CertificateConfiguration]] = Field(
        default=UNSET, alias="certificateConfigurations"
    )
    """The private certificate authority (CA) configurations for the identity provider. Use this to have AgentCore
    Identity trust a private CA when establishing TLS connections to identity provider endpoints. You can specify only
    one certificate authority configuration in this list. Provide the certificate by reference to an Amazon S3 object or
    an Amazon Web Services Secrets Manager secret. You can use this only together with privateEndpoint."""

    allowed_workload_configuration: Optional[AllowedWorkloadConfiguration] = Field(
        default=UNSET, alias="allowedWorkloadConfiguration"
    )


class CustomJwtAuthorizerConfigurationDict(TypedDict):
    discovery_url: str
    allowed_audience: NotRequired[list[str]]
    allowed_clients: NotRequired[list[str]]
    allowed_scopes: NotRequired[list[str]]
    advertised_scope_mapping: NotRequired[dict[str, str]]
    custom_claims: NotRequired[list[CustomClaimValidationTypeDict]]
    private_endpoint: NotRequired[PrivateEndpointDict]
    private_endpoint_overrides: NotRequired[list[PrivateEndpointOverrideDict]]
    certificate_configurations: NotRequired[list[CertificateConfigurationDict]]
    allowed_workload_configuration: NotRequired[AllowedWorkloadConfigurationDict]
