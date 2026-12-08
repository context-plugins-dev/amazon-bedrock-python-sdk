from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prompt_router_summary import PromptRouterSummary, PromptRouterSummaryDict


class ListPromptRoutersResponse(SdkBaseModel):
    prompt_router_summaries: Optional[list[PromptRouterSummary]] = Field(default=UNSET, alias="promptRouterSummaries")
    """A list of prompt router summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""


class ListPromptRoutersResponseDict(TypedDict):
    prompt_router_summaries: NotRequired[list[PromptRouterSummaryDict]]
    next_token: NotRequired[str]
