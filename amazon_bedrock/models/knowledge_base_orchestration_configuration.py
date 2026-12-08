from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_performance_configuration import (
    BedrockAgentPerformanceConfiguration,
    BedrockAgentPerformanceConfigurationDict,
)
from .knowledge_base_prompt_template import KnowledgeBasePromptTemplate, KnowledgeBasePromptTemplateDict
from .prompt_inference_configuration import PromptInferenceConfiguration, PromptInferenceConfigurationDict


class KnowledgeBaseOrchestrationConfiguration(SdkBaseModel):
    prompt_template: Optional[KnowledgeBasePromptTemplate] = Field(default=UNSET, alias="promptTemplate")
    inference_config: Optional[PromptInferenceConfiguration] = Field(default=UNSET, alias="inferenceConfig")
    """Exactly one member is set."""

    additional_model_request_fields: Optional[dict[str, dict[str, Any]]] = Field(
        default=UNSET, alias="additionalModelRequestFields"
    )
    """The additional model-specific request parameters as key-value pairs to be included in the request to the
    foundation model."""

    performance_config: Optional[BedrockAgentPerformanceConfiguration] = Field(default=UNSET, alias="performanceConfig")


class KnowledgeBaseOrchestrationConfigurationDict(TypedDict):
    prompt_template: NotRequired[KnowledgeBasePromptTemplateDict]
    inference_config: NotRequired[PromptInferenceConfigurationDict]
    additional_model_request_fields: NotRequired[dict[str, dict[str, Any]]]
    performance_config: NotRequired[BedrockAgentPerformanceConfigurationDict]
