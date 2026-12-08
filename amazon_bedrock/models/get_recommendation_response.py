from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_fbsmbl import StatusVariantFbsmblOrStr
from .enums.type_amazon_bedrock_recommendations_api import TypeAmazonBedrockRecommendationsApiOrStr
from .recommendation_config import RecommendationConfig, RecommendationConfigDict
from .recommendation_result import RecommendationResult, RecommendationResultDict


class GetRecommendationResponse(SdkBaseModel):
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

    recommendation_config: RecommendationConfig = Field(alias="recommendationConfig")
    """Exactly one member is set."""

    status: StatusVariantFbsmblOrStr
    """The current status of the recommendation."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the recommendation was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the recommendation was last updated."""

    recommendation_result: Optional[RecommendationResult] = Field(default=UNSET, alias="recommendationResult")
    """Exactly one member is set."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the KMS key used to encrypt recommendation data."""


class GetRecommendationResponseDict(TypedDict):
    recommendation_id: str
    recommendation_arn: str
    name: str
    description: NotRequired[str]
    type_: TypeAmazonBedrockRecommendationsApiOrStr
    recommendation_config: RecommendationConfigDict
    status: StatusVariantFbsmblOrStr
    created_at: str
    updated_at: str
    recommendation_result: NotRequired[RecommendationResultDict]
    kms_key_arn: NotRequired[str]
