from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_amazon_bedrock_vpcconfigurations_api import StatusAmazonBedrockVpcconfigurationsApiOrStr


class CreateVpcConfigurationResponse(SdkBaseModel):
    vpc_configuration_id: str = Field(alias="vpcConfigurationId")
    """The unique identifier of the VPC configuration that was created."""

    status: StatusAmazonBedrockVpcconfigurationsApiOrStr
    """The current status of the VPC configuration. Immediately after creation this is CREATING."""


class CreateVpcConfigurationResponseDict(TypedDict):
    vpc_configuration_id: str
    status: StatusAmazonBedrockVpcconfigurationsApiOrStr
