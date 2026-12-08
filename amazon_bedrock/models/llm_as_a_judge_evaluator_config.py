from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_agentcore_control_evaluator_model_config import (
    BedrockAgentcoreControlEvaluatorModelConfig,
    BedrockAgentcoreControlEvaluatorModelConfigDict,
)
from .rating_scale import RatingScale, RatingScaleDict


class LlmAsAJudgeEvaluatorConfig(SdkBaseModel):
    instructions: str
    """The evaluation instructions that guide the language model in assessing agent performance, including criteria and
    evaluation guidelines."""

    rating_scale: RatingScale = Field(alias="ratingScale")
    """Exactly one member is set."""

    model_config_value: BedrockAgentcoreControlEvaluatorModelConfig = Field(alias="modelConfig")
    """Exactly one member is set."""


class LlmAsAJudgeEvaluatorConfigDict(TypedDict):
    instructions: str
    rating_scale: RatingScaleDict
    model_config_value: BedrockAgentcoreControlEvaluatorModelConfigDict
