from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_alias_summary import FlowAliasSummary, FlowAliasSummaryDict


class ListFlowAliasesResponse(SdkBaseModel):
    flow_alias_summaries: list[FlowAliasSummary] = Field(alias="flowAliasSummaries")
    """A list, each member of which contains information about an alias."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListFlowAliasesResponseDict(TypedDict):
    flow_alias_summaries: list[FlowAliasSummaryDict]
    next_token: NotRequired[str]
