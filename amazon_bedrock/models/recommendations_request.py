from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_recommendations_request import TypeRecommendationsRequestOrStr
from .recommendation_config import RecommendationConfig, RecommendationConfigDict


class RecommendationsRequest(SdkBaseModel):
    name: str
    """The name of the recommendation. Must be unique within your account."""

    description: Optional[str] = UNSET
    """The description of the recommendation."""

    type_: TypeRecommendationsRequestOrStr = Field(alias="type")
    """The type of recommendation to generate. Valid values are SYSTEM_PROMPT_RECOMMENDATION for system prompt
    optimization or TOOL_DESCRIPTION_RECOMMENDATION for tool description optimization."""

    recommendation_config: RecommendationConfig = Field(alias="recommendationConfig")
    """Exactly one member is set."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the KMS key used to encrypt recommendation data. If provided, customer data is encrypted at rest with
    the specified key."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, the service ignores the request, but does not return an error."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to associate with the recommendation."""


class RecommendationsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    type_: TypeRecommendationsRequestOrStr
    recommendation_config: RecommendationConfigDict
    kms_key_arn: NotRequired[str]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
