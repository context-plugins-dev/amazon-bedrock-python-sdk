from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_memory_configuration import HarnessMemoryConfiguration, HarnessMemoryConfigurationDict


class UpdatedHarnessMemoryConfiguration(SdkBaseModel):
    optional_value: Optional[HarnessMemoryConfiguration] = Field(default=UNSET, alias="optionalValue")
    """Exactly one member is set."""


class UpdatedHarnessMemoryConfigurationDict(TypedDict):
    optional_value: NotRequired[HarnessMemoryConfigurationDict]
