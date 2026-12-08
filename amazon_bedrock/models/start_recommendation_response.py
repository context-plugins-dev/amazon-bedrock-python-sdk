from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_start_recommendation_response import StatusStartRecommendationResponseOrStr
from .enums.type_amazon_bedrock_recommendations_api import TypeAmazonBedrockRecommendationsApiOrStr
from .recommendation_config import RecommendationConfig, RecommendationConfigDict


class StartRecommendationResponse(SdkBaseModel):
    recommendation_id: str = Field(alias="recommendationId")
    """The unique identifier of the created recommendation."""

    recommendation_arn: str = Field(alias="recommendationArn")
    """The Amazon Resource Name (ARN) of the created recommendation."""

    name: str
    """The name of the recommendation."""

    description: Optional[str] = UNSET
    """The description of the recommendation."""

    type_: TypeAmazonBedrockRecommendationsApiOrStr = Field(alias="type")
    """The type of recommendation."""

    recommendation_config: RecommendationConfig = Field(alias="recommendationConfig")
    """Exactly one member is set."""

    status: StatusStartRecommendationResponseOrStr
    """The status of the recommendation."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the recommendation was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the recommendation was last updated."""


class StartRecommendationResponseDict(TypedDict):
    recommendation_id: str
    recommendation_arn: str
    name: str
    description: NotRequired[str]
    type_: TypeAmazonBedrockRecommendationsApiOrStr
    recommendation_config: RecommendationConfigDict
    status: StatusStartRecommendationResponseOrStr
    created_at: str
    updated_at: str
