from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .synchronization_configuration import SynchronizationConfiguration, SynchronizationConfigurationDict


class UpdatedSynchronizationConfiguration(SdkBaseModel):
    optional_value: Optional[SynchronizationConfiguration] = Field(default=UNSET, alias="optionalValue")


class UpdatedSynchronizationConfigurationDict(TypedDict):
    optional_value: NotRequired[SynchronizationConfigurationDict]
