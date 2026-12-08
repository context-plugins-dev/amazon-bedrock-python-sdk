from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_provider_volume_configuration import (
    CapacityProviderVolumeConfiguration,
    CapacityProviderVolumeConfigurationDict,
)
from .efs_access_point_configuration import EfsAccessPointConfiguration, EfsAccessPointConfigurationDict
from .s3_files_access_point_configuration import S3FilesAccessPointConfiguration, S3FilesAccessPointConfigurationDict
from .session_storage_configuration import SessionStorageConfiguration, SessionStorageConfigurationDict


class FilesystemConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    session_storage: Optional[SessionStorageConfiguration] = Field(default=UNSET, alias="sessionStorage")
    s3_files_access_point: Optional[S3FilesAccessPointConfiguration] = Field(default=UNSET, alias="s3FilesAccessPoint")
    efs_access_point: Optional[EfsAccessPointConfiguration] = Field(default=UNSET, alias="efsAccessPoint")
    capacity_provider_volume: Optional[CapacityProviderVolumeConfiguration] = Field(
        default=UNSET, alias="capacityProviderVolume"
    )


class FilesystemConfigurationDict(TypedDict):
    session_storage: NotRequired[SessionStorageConfigurationDict]
    s3_files_access_point: NotRequired[S3FilesAccessPointConfigurationDict]
    efs_access_point: NotRequired[EfsAccessPointConfigurationDict]
    capacity_provider_volume: NotRequired[CapacityProviderVolumeConfigurationDict]
