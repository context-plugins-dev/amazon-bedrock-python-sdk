from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_content import MemoryContent, MemoryContentDict
from .memory_record_metadata_value import MemoryRecordMetadataValue, MemoryRecordMetadataValueDict


class MemoryRecordUpdateInput(SdkBaseModel):
    memory_record_id: str = Field(alias="memoryRecordId")
    """The unique ID of the memory record to be updated."""

    timestamp: str
    """Time at which the memory record was updated"""

    content: Optional[MemoryContent] = UNSET
    """Exactly one member is set."""

    namespaces: Optional[list[str]] = UNSET
    """The updated list of namespace identifiers for categorizing the memory record."""

    source_namespaces: Optional[list[str]] = Field(default=UNSET, alias="sourceNamespaces")
    """The namespaces of the source memory record being updated. This value is used for IAM condition key
    authorization."""

    memory_strategy_id: Optional[str] = Field(default=UNSET, alias="memoryStrategyId")
    """The updated ID of the memory strategy that defines how this memory record is grouped."""

    metadata: Optional[dict[str, MemoryRecordMetadataValue]] = UNSET
    """Metadata key-value pairs to be stored with the memory record."""


class MemoryRecordUpdateInputDict(TypedDict):
    memory_record_id: str
    timestamp: str
    content: NotRequired[MemoryContentDict]
    namespaces: NotRequired[list[str]]
    source_namespaces: NotRequired[list[str]]
    memory_strategy_id: NotRequired[str]
    metadata: NotRequired[dict[str, MemoryRecordMetadataValueDict]]
