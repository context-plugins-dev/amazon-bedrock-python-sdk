from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .knowledge_base_summary import KnowledgeBaseSummary, KnowledgeBaseSummaryDict


class ListKnowledgeBasesResponse(SdkBaseModel):
    knowledge_base_summaries: list[KnowledgeBaseSummary] = Field(alias="knowledgeBaseSummaries")
    """A list of knowledge bases with information about each knowledge base."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListKnowledgeBasesResponseDict(TypedDict):
    knowledge_base_summaries: list[KnowledgeBaseSummaryDict]
    next_token: NotRequired[str]
