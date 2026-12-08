from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filesystem_configuration import FilesystemConfiguration, FilesystemConfigurationDict
from .lifecycle_configuration import LifecycleConfiguration, LifecycleConfigurationDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict


class HarnessAgentCoreRuntimeEnvironmentRequest(SdkBaseModel):
    lifecycle_configuration: Optional[LifecycleConfiguration] = Field(default=UNSET, alias="lifecycleConfiguration")
    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    filesystem_configurations: Optional[list[FilesystemConfiguration]] = Field(
        default=UNSET, alias="filesystemConfigurations"
    )
    """The filesystem configurations for the runtime environment."""


class HarnessAgentCoreRuntimeEnvironmentRequestDict(TypedDict):
    lifecycle_configuration: NotRequired[LifecycleConfigurationDict]
    network_configuration: NotRequired[NetworkConfigurationDict]
    filesystem_configurations: NotRequired[list[FilesystemConfigurationDict]]
