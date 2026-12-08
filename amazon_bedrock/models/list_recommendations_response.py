from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommendation_summary import RecommendationSummary, RecommendationSummaryDict


class ListRecommendationsResponse(SdkBaseModel):
    recommendation_summaries: list[RecommendationSummary] = Field(alias="recommendationSummaries")
    """The list of recommendation summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListRecommendationsResponseDict(TypedDict):
    recommendation_summaries: list[RecommendationSummaryDict]
    next_token: NotRequired[str]
