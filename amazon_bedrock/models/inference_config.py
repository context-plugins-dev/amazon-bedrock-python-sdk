from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_text_inference_config import (
    BedrockAgentRuntimeTextInferenceConfig,
    BedrockAgentRuntimeTextInferenceConfigDict,
)


class InferenceConfig(SdkBaseModel):
    text_inference_config: Optional[BedrockAgentRuntimeTextInferenceConfig] = Field(
        default=UNSET, alias="textInferenceConfig"
    )


class InferenceConfigDict(TypedDict):
    text_inference_config: NotRequired[BedrockAgentRuntimeTextInferenceConfigDict]
