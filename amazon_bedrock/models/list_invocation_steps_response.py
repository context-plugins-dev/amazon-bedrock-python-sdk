from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invocation_step_summary import InvocationStepSummary, InvocationStepSummaryDict


class ListInvocationStepsResponse(SdkBaseModel):
    invocation_step_summaries: list[InvocationStepSummary] = Field(alias="invocationStepSummaries")
    """A list of summaries for each invocation step associated with a session and if you specified it, an invocation
    within the session."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListInvocationStepsResponseDict(TypedDict):
    invocation_step_summaries: list[InvocationStepSummaryDict]
    next_token: NotRequired[str]
