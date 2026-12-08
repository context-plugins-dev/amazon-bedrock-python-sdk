from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EfsAccessPointConfiguration(SdkBaseModel):
    access_point_arn: str = Field(alias="accessPointArn")
    """The ARN of the EFS access point to mount into the AgentCore Runtime."""

    mount_path: str = Field(alias="mountPath")
    """The mount path for the EFS access point inside the AgentCore Runtime. The path must be under /mnt with exactly
    one subdirectory level (for example, /mnt/data)."""


class EfsAccessPointConfigurationDict(TypedDict):
    access_point_arn: str
    mount_path: str
