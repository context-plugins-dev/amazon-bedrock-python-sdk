from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_content import MemoryContent, MemoryContentDict
from .memory_record_metadata_value import MemoryRecordMetadataValue, MemoryRecordMetadataValueDict


class MemoryRecordSummary(SdkBaseModel):
    memory_record_id: str = Field(alias="memoryRecordId")
    """The unique identifier of the memory record."""

    content: MemoryContent
    """Exactly one member is set."""

    memory_strategy_id: str = Field(alias="memoryStrategyId")
    """The identifier of the memory strategy associated with this record."""

    namespaces: list[str]
    """The namespaces associated with this memory record."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the memory record was created."""

    score: Optional[float] = UNSET
    """The relevance score of the memory record when returned as part of a search result. Higher values indicate greater
    relevance to the search query."""

    timestamp: Optional[str] = UNSET
    """The timestamp based on which the memory record was ingested. This reflects the time of the source content that
    the record was derived from, which can differ from createdAt, the time the record itself was written."""

    metadata: Optional[dict[str, MemoryRecordMetadataValue]] = UNSET
    """A map of metadata key-value pairs associated with a memory record."""


class MemoryRecordSummaryDict(TypedDict):
    memory_record_id: str
    content: MemoryContentDict
    memory_strategy_id: str
    namespaces: list[str]
    created_at: str
    score: NotRequired[float]
    timestamp: NotRequired[str]
    metadata: NotRequired[dict[str, MemoryRecordMetadataValueDict]]
