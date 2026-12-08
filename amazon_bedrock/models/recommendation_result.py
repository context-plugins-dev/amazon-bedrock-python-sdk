from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .system_prompt_recommendation_result import SystemPromptRecommendationResult, SystemPromptRecommendationResultDict
from .tool_description_recommendation_result import (
    ToolDescriptionRecommendationResult,
    ToolDescriptionRecommendationResultDict,
)


class RecommendationResult(SdkBaseModel):
    """Exactly one member is set."""

    system_prompt_recommendation_result: Optional[SystemPromptRecommendationResult] = Field(
        default=UNSET, alias="systemPromptRecommendationResult"
    )
    tool_description_recommendation_result: Optional[ToolDescriptionRecommendationResult] = Field(
        default=UNSET, alias="toolDescriptionRecommendationResult"
    )


class RecommendationResultDict(TypedDict):
    system_prompt_recommendation_result: NotRequired[SystemPromptRecommendationResultDict]
    tool_description_recommendation_result: NotRequired[ToolDescriptionRecommendationResultDict]
