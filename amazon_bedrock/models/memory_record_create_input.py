from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_content import MemoryContent, MemoryContentDict
from .memory_record_metadata_value import MemoryRecordMetadataValue, MemoryRecordMetadataValueDict


class MemoryRecordCreateInput(SdkBaseModel):
    request_identifier: str = Field(alias="requestIdentifier")
    """A client-provided identifier for tracking this specific record creation request."""

    namespaces: list[str]
    """A list of namespace identifiers that categorize or group the memory record."""

    content: MemoryContent
    """Exactly one member is set."""

    timestamp: str
    """Time at which the memory record was created."""

    memory_strategy_id: Optional[str] = Field(default=UNSET, alias="memoryStrategyId")
    """The ID of the memory strategy that defines how this memory record is grouped."""

    metadata: Optional[dict[str, MemoryRecordMetadataValue]] = UNSET
    """Metadata key-value pairs to be stored with the memory record."""


class MemoryRecordCreateInputDict(TypedDict):
    request_identifier: str
    namespaces: list[str]
    content: MemoryContentDict
    timestamp: str
    memory_strategy_id: NotRequired[str]
    metadata: NotRequired[dict[str, MemoryRecordMetadataValueDict]]
