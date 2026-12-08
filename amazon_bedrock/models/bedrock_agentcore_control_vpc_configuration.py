from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockAgentcoreControlVpcConfiguration(SdkBaseModel):
    subnets: list[str]
    """The IDs of the subnets in which to launch instances. You must specify at least one subnet."""

    security_groups: list[str] = Field(alias="securityGroups")
    """The IDs of the security groups to associate with the instances. You must specify at least one security group."""


class BedrockAgentcoreControlVpcConfigurationDict(TypedDict):
    subnets: list[str]
    security_groups: list[str]
