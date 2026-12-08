from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3FilesConfiguration(SdkBaseModel):
    access_point_arn: str = Field(alias="accessPointArn")
    """The Amazon Resource Name (ARN) of the Amazon Simple Storage Service (Amazon S3) Files access point to mount."""

    mount_path: str = Field(alias="mountPath")
    """The absolute path within the session at which the access point is mounted, for example /mnt/s3data. Each mount
    path must be unique across all file system configurations in the session."""

    file_system_arn: str = Field(alias="fileSystemArn")
    """The Amazon Resource Name (ARN) of the Amazon Simple Storage Service (Amazon S3) Files file system that owns the
    access point."""


class S3FilesConfigurationDict(TypedDict):
    access_point_arn: str
    mount_path: str
    file_system_arn: str
