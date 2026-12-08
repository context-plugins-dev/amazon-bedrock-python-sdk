from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_memory_metadata_filter import (
    AgenticRetrieveMemoryMetadataFilter,
    AgenticRetrieveMemoryMetadataFilterDict,
)


class AgenticRetrieveMemoryRetrievalConfig(SdkBaseModel):
    namespace: Optional[str] = UNSET
    """The namespace prefix to filter memory records by. The agent retrieves memory records in namespaces that start
    with the provided prefix. You must specify either namespace or namespacePath."""

    namespace_path: Optional[str] = Field(default=UNSET, alias="namespacePath")
    """The parent namespace to use for hierarchical retrievals. The agent retrieves all memory records whose namespace
    falls under the same parent hierarchy. You must specify either namespace or namespacePath."""

    strategy_id: Optional[str] = Field(default=UNSET, alias="strategyId")
    """The extraction strategy ID that restricts retrieval to memory records produced by a single strategy. Omit this
    parameter to retrieve records from every strategy on the memory resource."""

    metadata_filters: Optional[list[AgenticRetrieveMemoryMetadataFilter]] = Field(
        default=UNSET, alias="metadataFilters"
    )
    """The metadata filter expressions that restrict retrieval to matching memory records. You can specify a maximum of
    5 expressions."""


class AgenticRetrieveMemoryRetrievalConfigDict(TypedDict):
    namespace: NotRequired[str]
    namespace_path: NotRequired[str]
    strategy_id: NotRequired[str]
    metadata_filters: NotRequired[list[AgenticRetrieveMemoryMetadataFilterDict]]
