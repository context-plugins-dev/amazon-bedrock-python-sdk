from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SessionStorageConfiguration(SdkBaseModel):
    mount_path: str = Field(alias="mountPath")
    """The mount path for the session storage filesystem inside the AgentCore Runtime. The path must be under /mnt with
    exactly one subdirectory level (for example, /mnt/data)."""


class SessionStorageConfigurationDict(TypedDict):
    mount_path: str
