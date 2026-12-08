from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_metadata_configuration import (
    BedrockAgentcoreControlMetadataConfiguration,
    BedrockAgentcoreControlMetadataConfigurationDict,
)
from .certificate_configuration import CertificateConfiguration, CertificateConfigurationDict
from .credential_provider_configuration import CredentialProviderConfiguration, CredentialProviderConfigurationDict
from .private_endpoint import PrivateEndpoint, PrivateEndpointDict
from .target_configuration import TargetConfiguration, TargetConfigurationDict


class GatewaysTargetsRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the gateway target. The name must be unique within the gateway."""

    description: Optional[str] = UNSET
    """The description of the gateway target."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    target_configuration: TargetConfiguration = Field(alias="targetConfiguration")
    """Exactly one member is set."""

    credential_provider_configurations: Optional[list[CredentialProviderConfiguration]] = Field(
        default=UNSET, alias="credentialProviderConfigurations"
    )
    """The credential provider configurations for the target. These configurations specify how the gateway authenticates
    with the target endpoint."""

    metadata_configuration: Optional[BedrockAgentcoreControlMetadataConfiguration] = Field(
        default=UNSET, alias="metadataConfiguration"
    )
    private_endpoint: Optional[PrivateEndpoint] = Field(default=UNSET, alias="privateEndpoint")
    """Exactly one member is set."""

    certificate_configurations: Optional[list[CertificateConfiguration]] = Field(
        default=UNSET, alias="certificateConfigurations"
    )
    """The private certificate authority (CA) configurations for the gateway target. Use this to have the gateway trust
    a private CA when it establishes TLS connections to the target endpoint. Provide each certificate by reference to an
    Amazon S3 object or an Amazon Web Services Secrets Manager secret. You can specify only one certificate authority
    configuration in this list."""


class GatewaysTargetsRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    client_token: NotRequired[str]
    target_configuration: TargetConfigurationDict
    credential_provider_configurations: NotRequired[list[CredentialProviderConfigurationDict]]
    metadata_configuration: NotRequired[BedrockAgentcoreControlMetadataConfigurationDict]
    private_endpoint: NotRequired[PrivateEndpointDict]
    certificate_configurations: NotRequired[list[CertificateConfigurationDict]]
