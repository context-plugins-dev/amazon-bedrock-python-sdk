from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_metadata_filter_expression import MemoryMetadataFilterExpression, MemoryMetadataFilterExpressionDict


class MemoriesMemoryRecordsRequest(SdkBaseModel):
    namespace: Optional[str] = UNSET
    """The exact namespace to filter memory records by. Returns all memory records that matches the provided namespace.
    Either namespace or namespacePath is required."""

    namespace_path: Optional[str] = Field(default=UNSET, alias="namespacePath")
    """Use namespacePath for hierarchical retrievals. Return all memory records where namespace falls under the same
    parent hierarchy. Either namespace or namespacePath is required."""

    memory_strategy_id: Optional[str] = Field(default=UNSET, alias="memoryStrategyId")
    """The memory strategy identifier to filter memory records by. If specified, only memory records with this strategy
    ID are returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call. The default value is 20."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    metadata_filters: Optional[list[MemoryMetadataFilterExpression]] = Field(default=UNSET, alias="metadataFilters")
    """A list of metadata filter expressions to scope the returned memory records."""


class MemoriesMemoryRecordsRequestDict(TypedDict):
    namespace: NotRequired[str]
    namespace_path: NotRequired[str]
    memory_strategy_id: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    metadata_filters: NotRequired[list[MemoryMetadataFilterExpressionDict]]
