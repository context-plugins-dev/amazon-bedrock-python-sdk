from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .agent_runtime_artifact import AgentRuntimeArtifact, AgentRuntimeArtifactDict
from .allowed_port import AllowedPort, AllowedPortDict
from .authorizer_configuration import AuthorizerConfiguration, AuthorizerConfigurationDict
from .capacity_provider_configuration import CapacityProviderConfiguration, CapacityProviderConfigurationDict
from .enums.status_variant_rybwgc import StatusVariantRybwgcOrStr
from .filesystem_configuration import FilesystemConfiguration, FilesystemConfigurationDict
from .lifecycle_configuration import LifecycleConfiguration, LifecycleConfigurationDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .protocol_configuration import ProtocolConfiguration, ProtocolConfigurationDict
from .request_header_configuration import RequestHeaderConfiguration, RequestHeaderConfigurationDict
from .resource_configuration import ResourceConfiguration, ResourceConfigurationDict
from .runtime_hooks_configuration import RuntimeHooksConfiguration, RuntimeHooksConfigurationDict
from .runtime_metadata_configuration import RuntimeMetadataConfiguration, RuntimeMetadataConfigurationDict
from .workload_identity_details import WorkloadIdentityDetails, WorkloadIdentityDetailsDict


class GetAgentRuntimeResponse(SdkBaseModel):
    agent_runtime_arn: str = Field(alias="agentRuntimeArn")
    """The Amazon Resource Name (ARN) of the AgentCore Runtime."""

    agent_runtime_name: str = Field(alias="agentRuntimeName")
    """The name of the AgentCore Runtime."""

    agent_runtime_id: str = Field(alias="agentRuntimeId")
    """The unique identifier of the AgentCore Runtime."""

    agent_runtime_version: str = Field(alias="agentRuntimeVersion")
    """The version of the AgentCore Runtime."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the AgentCore Runtime was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the AgentCore Runtime was last updated."""

    role_arn: str = Field(alias="roleArn")
    """The IAM role ARN that provides permissions for the AgentCore Runtime."""

    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    status: StatusVariantRybwgcOrStr
    """The current status of the AgentCore Runtime."""

    lifecycle_configuration: LifecycleConfiguration = Field(alias="lifecycleConfiguration")
    hooks_configuration: Optional[RuntimeHooksConfiguration] = Field(default=UNSET, alias="hooksConfiguration")
    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason for failure if the AgentCore Runtime is in a failed state."""

    description: Optional[str] = UNSET
    """The description of the AgentCore Runtime."""

    workload_identity_details: Optional[WorkloadIdentityDetails] = Field(default=UNSET, alias="workloadIdentityDetails")
    agent_runtime_artifact: Optional[AgentRuntimeArtifact] = Field(default=UNSET, alias="agentRuntimeArtifact")
    """Exactly one member is set."""

    protocol_configuration: Optional[ProtocolConfiguration] = Field(default=UNSET, alias="protocolConfiguration")
    environment_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="environmentVariables")
    """Environment variables set in the AgentCore Runtime environment."""

    authorizer_configuration: Optional[AuthorizerConfiguration] = Field(default=UNSET, alias="authorizerConfiguration")
    """Exactly one member is set."""

    request_header_configuration: Optional[RequestHeaderConfiguration] = Field(
        default=UNSET, alias="requestHeaderConfiguration"
    )
    """Exactly one member is set."""

    metadata_configuration: Optional[RuntimeMetadataConfiguration] = Field(default=UNSET, alias="metadataConfiguration")
    filesystem_configurations: Optional[list[FilesystemConfiguration]] = Field(
        default=UNSET, alias="filesystemConfigurations"
    )
    """The filesystem configurations mounted into the AgentCore Runtime."""

    capacity_provider_configuration: Optional[CapacityProviderConfiguration] = Field(
        default=UNSET, alias="capacityProviderConfiguration"
    )
    platform_version: Optional[str] = Field(default=UNSET, alias="platformVersion")
    """The version of the runtime platform used by the AgentCore Runtime."""

    allowed_ports: Optional[list[AllowedPort]] = Field(default=UNSET, alias="allowedPorts")
    """The additional ports on the AgentCore Runtime that are reachable through the runtime's session URL."""

    resource_configurations: Optional[list[ResourceConfiguration]] = Field(
        default=UNSET, alias="resourceConfigurations"
    )
    """The resource configurations for the AgentCore Runtime."""


class GetAgentRuntimeResponseDict(TypedDict):
    agent_runtime_arn: str
    agent_runtime_name: str
    agent_runtime_id: str
    agent_runtime_version: str
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
    role_arn: str
    network_configuration: NotRequired[NetworkConfigurationDict]
    status: StatusVariantRybwgcOrStr
    lifecycle_configuration: LifecycleConfigurationDict
    hooks_configuration: NotRequired[RuntimeHooksConfigurationDict]
    failure_reason: NotRequired[str]
    description: NotRequired[str]
    workload_identity_details: NotRequired[WorkloadIdentityDetailsDict]
    agent_runtime_artifact: NotRequired[AgentRuntimeArtifactDict]
    protocol_configuration: NotRequired[ProtocolConfigurationDict]
    environment_variables: NotRequired[dict[str, str]]
    authorizer_configuration: NotRequired[AuthorizerConfigurationDict]
    request_header_configuration: NotRequired[RequestHeaderConfigurationDict]
    metadata_configuration: NotRequired[RuntimeMetadataConfigurationDict]
    filesystem_configurations: NotRequired[list[FilesystemConfigurationDict]]
    capacity_provider_configuration: NotRequired[CapacityProviderConfigurationDict]
    platform_version: NotRequired[str]
    allowed_ports: NotRequired[list[AllowedPortDict]]
    resource_configurations: NotRequired[list[ResourceConfigurationDict]]
