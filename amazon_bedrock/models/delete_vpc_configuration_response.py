from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_delete_vpc_configuration_response import StatusDeleteVpcConfigurationResponseOrStr


class DeleteVpcConfigurationResponse(SdkBaseModel):
    vpc_configuration_id: str = Field(alias="vpcConfigurationId")
    """The unique identifier of the VPC configuration being deleted."""

    status: StatusDeleteVpcConfigurationResponseOrStr
    """The current status of the VPC configuration. Immediately after a delete request this is DELETING."""


class DeleteVpcConfigurationResponseDict(TypedDict):
    vpc_configuration_id: str
    status: StatusDeleteVpcConfigurationResponseOrStr
