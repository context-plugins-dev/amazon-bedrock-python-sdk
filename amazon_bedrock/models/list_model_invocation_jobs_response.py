from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_invocation_job_summary import ModelInvocationJobSummary, ModelInvocationJobSummaryDict


class ListModelInvocationJobsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more results than can fit in the response, a nextToken is returned. Use the nextToken in a request
    to return the next batch of results."""

    invocation_job_summaries: Optional[list[ModelInvocationJobSummary]] = Field(
        default=UNSET, alias="invocationJobSummaries"
    )
    """A list of items, each of which contains a summary about a batch inference job."""


class ListModelInvocationJobsResponseDict(TypedDict):
    next_token: NotRequired[str]
    invocation_job_summaries: NotRequired[list[ModelInvocationJobSummaryDict]]
