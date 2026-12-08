from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_content import MemoryContent, MemoryContentDict
from .memory_record_metadata_value import MemoryRecordMetadataValue, MemoryRecordMetadataValueDict


class MemoryRecord(SdkBaseModel):
    memory_record_id: str = Field(alias="memoryRecordId")
    """The unique identifier of the memory record."""

    content: MemoryContent
    """Exactly one member is set."""

    memory_strategy_id: str = Field(alias="memoryStrategyId")
    """The identifier of the memory strategy associated with this record."""

    namespaces: list[str]
    """The namespaces associated with this memory record. Namespaces help organize and categorize memory records."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the memory record was created."""

    timestamp: Optional[str] = UNSET
    """The timestamp based on which the memory record was ingested. This reflects the time of the source content that
    the record was derived from, which can differ from createdAt, the time the record itself was written."""

    metadata: Optional[dict[str, MemoryRecordMetadataValue]] = UNSET
    """A map of metadata key-value pairs associated with a memory record."""

    expires_at: Optional[str] = Field(default=UNSET, alias="expiresAt")
    """The timestamp at which the memory record expires and becomes eligible for deletion. This value is set when a
    record expiry (long-term memory time-to-live) applies to the record, either from the strategy the record belongs to
    or from a record expiry provided on the batch request that created or updated it. If the record has no expiry
    configured, this value is not present and the record does not expire."""


class MemoryRecordDict(TypedDict):
    memory_record_id: str
    content: MemoryContentDict
    memory_strategy_id: str
    namespaces: list[str]
    created_at: str
    timestamp: NotRequired[str]
    metadata: NotRequired[dict[str, MemoryRecordMetadataValueDict]]
    expires_at: NotRequired[str]
