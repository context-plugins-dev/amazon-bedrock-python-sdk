from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ingestion_job_summary import IngestionJobSummary, IngestionJobSummaryDict


class ListIngestionJobsResponse(SdkBaseModel):
    ingestion_job_summaries: list[IngestionJobSummary] = Field(alias="ingestionJobSummaries")
    """A list of data ingestion jobs with information about each job."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListIngestionJobsResponseDict(TypedDict):
    ingestion_job_summaries: list[IngestionJobSummaryDict]
    next_token: NotRequired[str]
