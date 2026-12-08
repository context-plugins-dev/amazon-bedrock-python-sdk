from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_model_summary import CustomModelSummary, CustomModelSummaryDict


class ListCustomModelsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""

    model_summaries: Optional[list[CustomModelSummary]] = Field(default=UNSET, alias="modelSummaries")
    """Model summaries."""


class ListCustomModelsResponseDict(TypedDict):
    next_token: NotRequired[str]
    model_summaries: NotRequired[list[CustomModelSummaryDict]]
