from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_execution_summary import FlowExecutionSummary, FlowExecutionSummaryDict


class ListFlowExecutionsResponse(SdkBaseModel):
    flow_execution_summaries: list[FlowExecutionSummary] = Field(alias="flowExecutionSummaries")
    """A list of flow execution summaries. Each summary includes the execution ARN, flow identifier, flow alias
    identifier, flow version, status, and timestamps."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next set of results. This value is returned if more results are available."""


class ListFlowExecutionsResponseDict(TypedDict):
    flow_execution_summaries: list[FlowExecutionSummaryDict]
    next_token: NotRequired[str]
