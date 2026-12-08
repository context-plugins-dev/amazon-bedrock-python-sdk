from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .authorization_data import AuthorizationData, AuthorizationDataDict
from .bedrock_agentcore_control_metadata_configuration import (
    BedrockAgentcoreControlMetadataConfiguration,
    BedrockAgentcoreControlMetadataConfigurationDict,
)
from .certificate_configuration import CertificateConfiguration, CertificateConfigurationDict
from .credential_provider_configuration import CredentialProviderConfiguration, CredentialProviderConfigurationDict
from .enums.protocol_type_get_gateway_target_response import ProtocolTypeGetGatewayTargetResponseOrStr
from .enums.status_get_gateway_target_response import StatusGetGatewayTargetResponseOrStr
from .managed_resource_details import ManagedResourceDetails, ManagedResourceDetailsDict
from .private_endpoint import PrivateEndpoint, PrivateEndpointDict
from .target_configuration import TargetConfiguration, TargetConfigurationDict


class GetGatewayTargetResponse(SdkBaseModel):
    gateway_arn: str = Field(alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway."""

    target_id: str = Field(alias="targetId")
    """The unique identifier of the gateway target."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the gateway target was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the gateway target was last updated."""

    status: StatusGetGatewayTargetResponseOrStr
    """The current status of the gateway target."""

    status_reasons: Optional[list[str]] = Field(default=UNSET, alias="statusReasons")
    """The reasons for the current status of the gateway target."""

    name: str
    """The name of the gateway target."""

    description: Optional[str] = UNSET
    """The description of the gateway target."""

    target_configuration: TargetConfiguration = Field(alias="targetConfiguration")
    """Exactly one member is set."""

    credential_provider_configurations: list[CredentialProviderConfiguration] = Field(
        alias="credentialProviderConfigurations"
    )
    """The credential provider configurations for the gateway target."""

    last_synchronized_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastSynchronizedAt")
    """The last synchronization of the target."""

    metadata_configuration: Optional[BedrockAgentcoreControlMetadataConfiguration] = Field(
        default=UNSET, alias="metadataConfiguration"
    )
    private_endpoint: Optional[PrivateEndpoint] = Field(default=UNSET, alias="privateEndpoint")
    """Exactly one member is set."""

    private_endpoint_managed_resources: Optional[list[ManagedResourceDetails]] = Field(
        default=UNSET, alias="privateEndpointManagedResources"
    )
    """The managed resources created by the gateway for private endpoint connectivity."""

    authorization_data: Optional[AuthorizationData] = Field(default=UNSET, alias="authorizationData")
    """Exactly one member is set."""

    protocol_type: Optional[ProtocolTypeGetGatewayTargetResponseOrStr] = Field(default=UNSET, alias="protocolType")
    """The protocol type of the gateway target."""

    certificate_configurations: Optional[list[CertificateConfiguration]] = Field(
        default=UNSET, alias="certificateConfigurations"
    )
    """The private certificate authority (CA) configurations for the gateway target."""


class GetGatewayTargetResponseDict(TypedDict):
    gateway_arn: str
    target_id: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    status: StatusGetGatewayTargetResponseOrStr
    status_reasons: NotRequired[list[str]]
    name: str
    description: NotRequired[str]
    target_configuration: TargetConfigurationDict
    credential_provider_configurations: list[CredentialProviderConfigurationDict]
    last_synchronized_at: NotRequired[RFC3339DateTime]
    metadata_configuration: NotRequired[BedrockAgentcoreControlMetadataConfigurationDict]
    private_endpoint: NotRequired[PrivateEndpointDict]
    private_endpoint_managed_resources: NotRequired[list[ManagedResourceDetailsDict]]
    authorization_data: NotRequired[AuthorizationDataDict]
    protocol_type: NotRequired[ProtocolTypeGetGatewayTargetResponseOrStr]
    certificate_configurations: NotRequired[list[CertificateConfigurationDict]]
