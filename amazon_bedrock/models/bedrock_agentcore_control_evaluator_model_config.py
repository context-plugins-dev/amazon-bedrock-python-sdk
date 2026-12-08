from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_evaluator_model_config import BedrockEvaluatorModelConfig, BedrockEvaluatorModelConfigDict
from .open_responses_evaluator_model_config import (
    OpenResponsesEvaluatorModelConfig,
    OpenResponsesEvaluatorModelConfigDict,
)


class BedrockAgentcoreControlEvaluatorModelConfig(SdkBaseModel):
    """Exactly one member is set."""

    bedrock_evaluator_model_config: Optional[BedrockEvaluatorModelConfig] = Field(
        default=UNSET, alias="bedrockEvaluatorModelConfig"
    )
    responses_evaluator_model_config: Optional[OpenResponsesEvaluatorModelConfig] = Field(
        default=UNSET, alias="responsesEvaluatorModelConfig"
    )


class BedrockAgentcoreControlEvaluatorModelConfigDict(TypedDict):
    bedrock_evaluator_model_config: NotRequired[BedrockEvaluatorModelConfigDict]
    responses_evaluator_model_config: NotRequired[OpenResponsesEvaluatorModelConfigDict]
