from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_amazon_bedrock_recommendations_api import StatusAmazonBedrockRecommendationsApiOrStr


class DeleteRecommendationResponse(SdkBaseModel):
    recommendation_id: str = Field(alias="recommendationId")
    """The unique identifier of the deleted recommendation."""

    status: StatusAmazonBedrockRecommendationsApiOrStr
    """The status of the recommendation deletion operation."""


class DeleteRecommendationResponseDict(TypedDict):
    recommendation_id: str
    status: StatusAmazonBedrockRecommendationsApiOrStr
