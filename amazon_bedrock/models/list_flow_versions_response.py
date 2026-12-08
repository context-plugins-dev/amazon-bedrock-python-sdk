from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_version_summary import FlowVersionSummary, FlowVersionSummaryDict


class ListFlowVersionsResponse(SdkBaseModel):
    flow_version_summaries: list[FlowVersionSummary] = Field(alias="flowVersionSummaries")
    """A list, each member of which contains information about a flow."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListFlowVersionsResponseDict(TypedDict):
    flow_version_summaries: list[FlowVersionSummaryDict]
    next_token: NotRequired[str]
