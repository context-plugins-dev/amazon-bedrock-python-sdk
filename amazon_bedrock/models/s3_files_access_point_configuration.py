from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3FilesAccessPointConfiguration(SdkBaseModel):
    access_point_arn: str = Field(alias="accessPointArn")
    """The ARN of the S3 Files access point to mount into the AgentCore Runtime."""

    mount_path: str = Field(alias="mountPath")
    """The mount path for the S3 Files access point inside the AgentCore Runtime. The path must be under /mnt with
    exactly one subdirectory level (for example, /mnt/data)."""


class S3FilesAccessPointConfigurationDict(TypedDict):
    access_point_arn: str
    mount_path: str
