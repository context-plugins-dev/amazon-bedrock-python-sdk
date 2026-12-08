from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_summary import MemorySummary, MemorySummaryDict


class ListMemoriesOutput(SdkBaseModel):
    memories: list[MemorySummary]
    """The list of AgentCore Memory resource summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results."""


class ListMemoriesOutputDict(TypedDict):
    memories: list[MemorySummaryDict]
    next_token: NotRequired[str]
