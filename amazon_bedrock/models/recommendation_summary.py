from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_fbsmbl import StatusVariantFbsmblOrStr
from .enums.type_amazon_bedrock_recommendations_api import TypeAmazonBedrockRecommendationsApiOrStr


class RecommendationSummary(SdkBaseModel):
    recommendation_id: str = Field(alias="recommendationId")
    """The unique identifier of the recommendation."""

    recommendation_arn: str = Field(alias="recommendationArn")
    """The Amazon Resource Name (ARN) of the recommendation."""

    name: str
    """The name of the recommendation."""

    description: Optional[str] = UNSET
    """The description of the recommendation."""

    type_: TypeAmazonBedrockRecommendationsApiOrStr = Field(alias="type")
    """The type of recommendation."""

    status: StatusVariantFbsmblOrStr
    """The current status of the recommendation."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the recommendation was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the recommendation was last updated."""


class RecommendationSummaryDict(TypedDict):
    recommendation_id: str
    recommendation_arn: str
    name: str
    description: NotRequired[str]
    type_: TypeAmazonBedrockRecommendationsApiOrStr
    status: StatusVariantFbsmblOrStr
    created_at: str
    updated_at: str
