from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_runtime_artifact import AgentRuntimeArtifact, AgentRuntimeArtifactDict
from .allowed_port import AllowedPort, AllowedPortDict
from .authorizer_configuration import AuthorizerConfiguration, AuthorizerConfigurationDict
from .capacity_provider_configuration import CapacityProviderConfiguration, CapacityProviderConfigurationDict
from .filesystem_configuration import FilesystemConfiguration, FilesystemConfigurationDict
from .lifecycle_configuration import LifecycleConfiguration, LifecycleConfigurationDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .protocol_configuration import ProtocolConfiguration, ProtocolConfigurationDict
from .request_header_configuration import RequestHeaderConfiguration, RequestHeaderConfigurationDict
from .resource_configuration import ResourceConfiguration, ResourceConfigurationDict
from .runtime_hooks_configuration import RuntimeHooksConfiguration, RuntimeHooksConfigurationDict


class RuntimesRequest(SdkBaseModel):
    agent_runtime_name: str = Field(alias="agentRuntimeName")
    """The name of the AgentCore Runtime."""

    agent_runtime_artifact: AgentRuntimeArtifact = Field(alias="agentRuntimeArtifact")
    """Exactly one member is set."""

    role_arn: str = Field(alias="roleArn")
    """The IAM role ARN that provides permissions for the AgentCore Runtime."""

    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request."""

    description: Optional[str] = UNSET
    """The description of the AgentCore Runtime."""

    authorizer_configuration: Optional[AuthorizerConfiguration] = Field(default=UNSET, alias="authorizerConfiguration")
    """Exactly one member is set."""

    request_header_configuration: Optional[RequestHeaderConfiguration] = Field(
        default=UNSET, alias="requestHeaderConfiguration"
    )
    """Exactly one member is set."""

    protocol_configuration: Optional[ProtocolConfiguration] = Field(default=UNSET, alias="protocolConfiguration")
    lifecycle_configuration: Optional[LifecycleConfiguration] = Field(default=UNSET, alias="lifecycleConfiguration")
    hooks_configuration: Optional[RuntimeHooksConfiguration] = Field(default=UNSET, alias="hooksConfiguration")
    environment_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="environmentVariables")
    """Environment variables to set in the AgentCore Runtime environment."""

    filesystem_configurations: Optional[list[FilesystemConfiguration]] = Field(
        default=UNSET, alias="filesystemConfigurations"
    )
    """The filesystem configurations to mount into the AgentCore Runtime. Use filesystem configurations to provide
    persistent storage to your AgentCore Runtime sessions."""

    capacity_provider_configuration: Optional[CapacityProviderConfiguration] = Field(
        default=UNSET, alias="capacityProviderConfiguration"
    )
    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to assign to the agent runtime. Tags enable you to categorize your resources in
    different ways, for example, by purpose, owner, or environment."""

    platform_version: Optional[str] = Field(default=UNSET, alias="platformVersion")
    """The version of the runtime platform to use for the AgentCore Runtime."""

    allowed_ports: Optional[list[AllowedPort]] = Field(default=UNSET, alias="allowedPorts")
    """The additional ports on the AgentCore Runtime that are reachable through the runtime's session URL. Specify one
    to five non-overlapping entries, each containing either a single port or an inclusive port range. Ports must be
    between 8000 and 12000, excluding the reserved port 8443."""

    resource_configurations: Optional[list[ResourceConfiguration]] = Field(
        default=UNSET, alias="resourceConfigurations"
    )
    """The resource configurations for the AgentCore Runtime, such as the minimum amount of memory to allocate to the
    runtime. You can specify at most one resource configuration."""


class RuntimesRequestDict(TypedDict):
    agent_runtime_name: str
    agent_runtime_artifact: AgentRuntimeArtifactDict
    role_arn: str
    network_configuration: NotRequired[NetworkConfigurationDict]
    client_token: NotRequired[str]
    description: NotRequired[str]
    authorizer_configuration: NotRequired[AuthorizerConfigurationDict]
    request_header_configuration: NotRequired[RequestHeaderConfigurationDict]
    protocol_configuration: NotRequired[ProtocolConfigurationDict]
    lifecycle_configuration: NotRequired[LifecycleConfigurationDict]
    hooks_configuration: NotRequired[RuntimeHooksConfigurationDict]
    environment_variables: NotRequired[dict[str, str]]
    filesystem_configurations: NotRequired[list[FilesystemConfigurationDict]]
    capacity_provider_configuration: NotRequired[CapacityProviderConfigurationDict]
    tags: NotRequired[dict[str, str]]
    platform_version: NotRequired[str]
    allowed_ports: NotRequired[list[AllowedPortDict]]
    resource_configurations: NotRequired[list[ResourceConfigurationDict]]
