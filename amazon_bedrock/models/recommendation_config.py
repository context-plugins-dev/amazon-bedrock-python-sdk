from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .system_prompt_recommendation_config import SystemPromptRecommendationConfig, SystemPromptRecommendationConfigDict
from .tool_description_recommendation_config import (
    ToolDescriptionRecommendationConfig,
    ToolDescriptionRecommendationConfigDict,
)


class RecommendationConfig(SdkBaseModel):
    """Exactly one member is set."""

    system_prompt_recommendation_config: Optional[SystemPromptRecommendationConfig] = Field(
        default=UNSET, alias="systemPromptRecommendationConfig"
    )
    tool_description_recommendation_config: Optional[ToolDescriptionRecommendationConfig] = Field(
        default=UNSET, alias="toolDescriptionRecommendationConfig"
    )


class RecommendationConfigDict(TypedDict):
    system_prompt_recommendation_config: NotRequired[SystemPromptRecommendationConfigDict]
    tool_description_recommendation_config: NotRequired[ToolDescriptionRecommendationConfigDict]
