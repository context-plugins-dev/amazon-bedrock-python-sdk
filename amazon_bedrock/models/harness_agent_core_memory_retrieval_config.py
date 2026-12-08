from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessAgentCoreMemoryRetrievalConfig(SdkBaseModel):
    top_k: Optional[int] = Field(default=UNSET, alias="topK")
    """The maximum number of memory entries to retrieve."""

    relevance_score: Optional[float] = Field(default=UNSET, alias="relevanceScore")
    """The minimum relevance score for retrieved memories."""

    strategy_id: Optional[str] = Field(default=UNSET, alias="strategyId")
    """The ID of the retrieval strategy to use."""


class HarnessAgentCoreMemoryRetrievalConfigDict(TypedDict):
    top_k: NotRequired[int]
    relevance_score: NotRequired[float]
    strategy_id: NotRequired[str]
