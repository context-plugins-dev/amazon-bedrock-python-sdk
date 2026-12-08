from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_customization_job_summary import ModelCustomizationJobSummary, ModelCustomizationJobSummaryDict


class ListModelCustomizationJobsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""

    model_customization_job_summaries: Optional[list[ModelCustomizationJobSummary]] = Field(
        default=UNSET, alias="modelCustomizationJobSummaries"
    )
    """Job summaries."""


class ListModelCustomizationJobsResponseDict(TypedDict):
    next_token: NotRequired[str]
    model_customization_job_summaries: NotRequired[list[ModelCustomizationJobSummaryDict]]
