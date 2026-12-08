from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .efs_configuration import EfsConfiguration, EfsConfigurationDict
from .s3_files_configuration import S3FilesConfiguration, S3FilesConfigurationDict


class ToolsFileSystemConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    s3_files_configuration: Optional[S3FilesConfiguration] = Field(default=UNSET, alias="s3FilesConfiguration")
    efs_configuration: Optional[EfsConfiguration] = Field(default=UNSET, alias="efsConfiguration")


class ToolsFileSystemConfigurationDict(TypedDict):
    s3_files_configuration: NotRequired[S3FilesConfigurationDict]
    efs_configuration: NotRequired[EfsConfigurationDict]
