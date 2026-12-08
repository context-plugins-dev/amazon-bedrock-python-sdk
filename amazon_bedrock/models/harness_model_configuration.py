from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_bedrock_model_config import HarnessBedrockModelConfig, HarnessBedrockModelConfigDict
from .harness_gemini_model_config import HarnessGeminiModelConfig, HarnessGeminiModelConfigDict
from .harness_lite_llm_model_config import HarnessLiteLlmModelConfig, HarnessLiteLlmModelConfigDict
from .harness_open_ai_model_config import HarnessOpenAiModelConfig, HarnessOpenAiModelConfigDict


class HarnessModelConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    bedrock_model_config: Optional[HarnessBedrockModelConfig] = Field(default=UNSET, alias="bedrockModelConfig")
    open_ai_model_config: Optional[HarnessOpenAiModelConfig] = Field(default=UNSET, alias="openAiModelConfig")
    gemini_model_config: Optional[HarnessGeminiModelConfig] = Field(default=UNSET, alias="geminiModelConfig")
    lite_llm_model_config: Optional[HarnessLiteLlmModelConfig] = Field(default=UNSET, alias="liteLlmModelConfig")


class HarnessModelConfigurationDict(TypedDict):
    bedrock_model_config: NotRequired[HarnessBedrockModelConfigDict]
    open_ai_model_config: NotRequired[HarnessOpenAiModelConfigDict]
    gemini_model_config: NotRequired[HarnessGeminiModelConfigDict]
    lite_llm_model_config: NotRequired[HarnessLiteLlmModelConfigDict]
