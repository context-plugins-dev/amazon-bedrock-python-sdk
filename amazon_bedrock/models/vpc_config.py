from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VpcConfig(SdkBaseModel):
    subnet_ids: list[str] = Field(alias="subnetIds")
    """An array of IDs for each subnet in the VPC to use."""

    security_group_ids: list[str] = Field(alias="securityGroupIds")
    """An array of IDs for each security group in the VPC to use."""


class VpcConfigDict(TypedDict):
    subnet_ids: list[str]
    security_group_ids: list[str]
