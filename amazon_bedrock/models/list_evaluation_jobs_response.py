from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_summary import EvaluationSummary, EvaluationSummaryDict


class ListEvaluationJobsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Continuation token from the previous response, for Amazon Bedrock to list the next set of results."""

    job_summaries: Optional[list[EvaluationSummary]] = Field(default=UNSET, alias="jobSummaries")
    """A list of summaries of the evaluation jobs."""


class ListEvaluationJobsResponseDict(TypedDict):
    next_token: NotRequired[str]
    job_summaries: NotRequired[list[EvaluationSummaryDict]]
