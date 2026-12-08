from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CapacityProviderVolumeConfiguration(SdkBaseModel):
    volume_name: str = Field(alias="volumeName")
    """The logical name of the capacity provider volume to mount. This name must match a volume that is defined in the
    capacity provider's list of volumes."""

    mount_path: str = Field(alias="mountPath")
    """The mount path for the capacity provider volume inside the AgentCore Runtime. The path must be under /mnt with
    exactly one subdirectory level (for example, /mnt/data)."""


class CapacityProviderVolumeConfigurationDict(TypedDict):
    volume_name: str
    mount_path: str
