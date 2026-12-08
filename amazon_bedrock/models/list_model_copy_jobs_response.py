from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_copy_job_summary import ModelCopyJobSummary, ModelCopyJobSummaryDict


class ListModelCopyJobsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""

    model_copy_job_summaries: Optional[list[ModelCopyJobSummary]] = Field(default=UNSET, alias="modelCopyJobSummaries")
    """A list of information about each model copy job."""


class ListModelCopyJobsResponseDict(TypedDict):
    next_token: NotRequired[str]
    model_copy_job_summaries: NotRequired[list[ModelCopyJobSummaryDict]]
