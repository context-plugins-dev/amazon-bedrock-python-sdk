from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .from_url_synchronization_configuration import (
    FromUrlSynchronizationConfiguration,
    FromUrlSynchronizationConfigurationDict,
)


class SynchronizationConfiguration(SdkBaseModel):
    from_url: Optional[FromUrlSynchronizationConfiguration] = Field(default=UNSET, alias="fromUrl")


class SynchronizationConfigurationDict(TypedDict):
    from_url: NotRequired[FromUrlSynchronizationConfigurationDict]
