from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceConfiguration(SdkBaseModel):
    minimum_memory_in_mi_b: int = Field(alias="minimumMemoryInMiB")
    """The minimum amount of memory, in mebibytes, to allocate to the AgentCore Runtime."""


class ResourceConfigurationDict(TypedDict):
    minimum_memory_in_mi_b: int
