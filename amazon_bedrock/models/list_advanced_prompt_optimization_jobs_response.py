from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_prompt_optimization_job_summary import (
    AdvancedPromptOptimizationJobSummary,
    AdvancedPromptOptimizationJobSummaryDict,
)


class ListAdvancedPromptOptimizationJobsResponse(SdkBaseModel):
    job_summaries: Optional[list[AdvancedPromptOptimizationJobSummary]] = Field(default=UNSET, alias="jobSummaries")
    """A list of advanced prompt optimization job summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token in a
    subsequent request to get the next set of results."""


class ListAdvancedPromptOptimizationJobsResponseDict(TypedDict):
    job_summaries: NotRequired[list[AdvancedPromptOptimizationJobSummaryDict]]
    next_token: NotRequired[str]
