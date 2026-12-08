from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filesystem_configuration import FilesystemConfiguration, FilesystemConfigurationDict
from .lifecycle_configuration import LifecycleConfiguration, LifecycleConfigurationDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict


class HarnessAgentCoreRuntimeEnvironment(SdkBaseModel):
    agent_runtime_arn: str = Field(alias="agentRuntimeArn")
    """The ARN of the underlying AgentCore Runtime."""

    agent_runtime_name: str = Field(alias="agentRuntimeName")
    """The name of the underlying AgentCore Runtime."""

    agent_runtime_id: str = Field(alias="agentRuntimeId")
    """The ID of the underlying AgentCore Runtime."""

    lifecycle_configuration: LifecycleConfiguration = Field(alias="lifecycleConfiguration")
    network_configuration: NetworkConfiguration = Field(alias="networkConfiguration")
    filesystem_configurations: Optional[list[FilesystemConfiguration]] = Field(
        default=UNSET, alias="filesystemConfigurations"
    )
    """The filesystem configurations for the runtime environment."""


class HarnessAgentCoreRuntimeEnvironmentDict(TypedDict):
    agent_runtime_arn: str
    agent_runtime_name: str
    agent_runtime_id: str
    lifecycle_configuration: LifecycleConfigurationDict
    network_configuration: NetworkConfigurationDict
    filesystem_configurations: NotRequired[list[FilesystemConfigurationDict]]
