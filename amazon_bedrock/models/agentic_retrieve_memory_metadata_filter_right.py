from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_memory_metadata_value import (
    AgenticRetrieveMemoryMetadataValue,
    AgenticRetrieveMemoryMetadataValueDict,
)


class AgenticRetrieveMemoryMetadataFilterRight(SdkBaseModel):
    """Exactly one member is set."""

    metadata_value: Optional[AgenticRetrieveMemoryMetadataValue] = Field(default=UNSET, alias="metadataValue")
    """Exactly one member is set."""


class AgenticRetrieveMemoryMetadataFilterRightDict(TypedDict):
    metadata_value: NotRequired[AgenticRetrieveMemoryMetadataValueDict]
