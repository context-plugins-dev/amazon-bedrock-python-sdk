from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_inference_configuration import (
    BedrockAgentcoreControlInferenceConfiguration,
    BedrockAgentcoreControlInferenceConfigurationDict,
)


class BedrockEvaluatorModelConfig(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The identifier of the Amazon Bedrock model to use for evaluation. Must be a supported foundation model available
    in your region."""

    inference_config: Optional[BedrockAgentcoreControlInferenceConfiguration] = Field(
        default=UNSET, alias="inferenceConfig"
    )
    additional_model_request_fields: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="additionalModelRequestFields"
    )
    """Additional model-specific request fields to customize model behavior beyond the standard inference
    configuration."""


class BedrockEvaluatorModelConfigDict(TypedDict):
    model_id: str
    inference_config: NotRequired[BedrockAgentcoreControlInferenceConfigurationDict]
    additional_model_request_fields: NotRequired[dict[str, Any]]
