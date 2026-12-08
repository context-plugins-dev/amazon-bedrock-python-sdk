from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_import_job_summary import ModelImportJobSummary, ModelImportJobSummaryDict


class ListModelImportJobsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, enter the token
    returned in the nextToken field in the response in this field to return the next batch of results."""

    model_import_job_summaries: Optional[list[ModelImportJobSummary]] = Field(
        default=UNSET, alias="modelImportJobSummaries"
    )
    """Import job summaries."""


class ListModelImportJobsResponseDict(TypedDict):
    next_token: NotRequired[str]
    model_import_job_summaries: NotRequired[list[ModelImportJobSummaryDict]]
