from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .vpc_configuration import VpcConfiguration, VpcConfigurationDict


class GetVpcConfigurationResponse(SdkBaseModel):
    vpc_configuration: VpcConfiguration = Field(alias="vpcConfiguration")


class GetVpcConfigurationResponseDict(TypedDict):
    vpc_configuration: VpcConfigurationDict
