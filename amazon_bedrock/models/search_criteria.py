from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_metadata_filter_expression_amazon_bedrock_operations_api import (
    MemoryMetadataFilterExpressionAmazonBedrockOperationsApi,
    MemoryMetadataFilterExpressionAmazonBedrockOperationsApiDict,
)


class SearchCriteria(SdkBaseModel):
    search_query: str = Field(alias="searchQuery")
    """The search query to use for finding relevant memory records."""

    memory_strategy_id: Optional[str] = Field(default=UNSET, alias="memoryStrategyId")
    """The memory strategy identifier to filter memory records by."""

    top_k: Optional[int] = Field(default=UNSET, alias="topK")
    """The maximum number of top-scoring memory records to return. This value is used for semantic search ranking."""

    metadata_filters: Optional[list[MemoryMetadataFilterExpressionAmazonBedrockOperationsApi]] = Field(
        default=UNSET, alias="metadataFilters"
    )
    """Filters to apply to metadata associated with a memory."""


class SearchCriteriaDict(TypedDict):
    search_query: str
    memory_strategy_id: NotRequired[str]
    top_k: NotRequired[int]
    metadata_filters: NotRequired[list[MemoryMetadataFilterExpressionAmazonBedrockOperationsApiDict]]
