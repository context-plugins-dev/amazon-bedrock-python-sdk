from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invocation_summary import InvocationSummary, InvocationSummaryDict


class ListInvocationsResponse(SdkBaseModel):
    invocation_summaries: list[InvocationSummary] = Field(alias="invocationSummaries")
    """A list of invocation summaries associated with the session."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListInvocationsResponseDict(TypedDict):
    invocation_summaries: list[InvocationSummaryDict]
    next_token: NotRequired[str]
