from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_record_summary import MemoryRecordSummary, MemoryRecordSummaryDict


class RetrieveMemoryRecordsOutput(SdkBaseModel):
    memory_record_summaries: list[MemoryRecordSummary] = Field(alias="memoryRecordSummaries")
    """The list of memory record summaries that match the search criteria, ordered by relevance."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use in a subsequent request to get the next set of results. This value is null when there are no
    more results to return."""


class RetrieveMemoryRecordsOutputDict(TypedDict):
    memory_record_summaries: list[MemoryRecordSummaryDict]
    next_token: NotRequired[str]
