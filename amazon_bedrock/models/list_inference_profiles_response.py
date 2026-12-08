from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inference_profile_summary import InferenceProfileSummary, InferenceProfileSummaryDict


class ListInferenceProfilesResponse(SdkBaseModel):
    inference_profile_summaries: Optional[list[InferenceProfileSummary]] = Field(
        default=UNSET, alias="inferenceProfileSummaries"
    )
    """A list of information about each inference profile that you can use."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListInferenceProfilesResponseDict(TypedDict):
    inference_profile_summaries: NotRequired[list[InferenceProfileSummaryDict]]
    next_token: NotRequired[str]
