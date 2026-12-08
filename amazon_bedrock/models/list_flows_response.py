from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_summary import FlowSummary, FlowSummaryDict


class ListFlowsResponse(SdkBaseModel):
    flow_summaries: list[FlowSummary] = Field(alias="flowSummaries")
    """A list, each member of which contains information about a flow."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListFlowsResponseDict(TypedDict):
    flow_summaries: list[FlowSummaryDict]
    next_token: NotRequired[str]
