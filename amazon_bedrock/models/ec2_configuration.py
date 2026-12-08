from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_vpc_configuration import (
    BedrockAgentcoreControlVpcConfiguration,
    BedrockAgentcoreControlVpcConfigurationDict,
)
from .instance_lifecycle_configuration import InstanceLifecycleConfiguration, InstanceLifecycleConfigurationDict
from .launch_template_source import LaunchTemplateSource, LaunchTemplateSourceDict
from .root_volume_configuration import RootVolumeConfiguration, RootVolumeConfigurationDict
from .volume_configuration import VolumeConfiguration, VolumeConfigurationDict


class Ec2Configuration(SdkBaseModel):
    launch_template_source: LaunchTemplateSource = Field(alias="launchTemplateSource")
    """Exactly one member is set."""

    vpc_configuration: BedrockAgentcoreControlVpcConfiguration = Field(alias="vpcConfiguration")
    volumes: Optional[list[VolumeConfiguration]] = UNSET
    """The named persistent Amazon EBS volumes for the capacity provider. A capacity provider can define up to five
    volumes."""

    lifecycle_configuration: Optional[InstanceLifecycleConfiguration] = Field(
        default=UNSET, alias="lifecycleConfiguration"
    )
    root_volume: Optional[RootVolumeConfiguration] = Field(default=UNSET, alias="rootVolume")


class Ec2ConfigurationDict(TypedDict):
    launch_template_source: LaunchTemplateSourceDict
    vpc_configuration: BedrockAgentcoreControlVpcConfigurationDict
    volumes: NotRequired[list[VolumeConfigurationDict]]
    lifecycle_configuration: NotRequired[InstanceLifecycleConfigurationDict]
    root_volume: NotRequired[RootVolumeConfigurationDict]
