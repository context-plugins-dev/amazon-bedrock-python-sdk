from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_performance_configuration import (
    BedrockAgentRuntimePerformanceConfiguration,
    BedrockAgentRuntimePerformanceConfigurationDict,
)
from .bedrock_agent_runtime_prompt_template import (
    BedrockAgentRuntimePromptTemplate,
    BedrockAgentRuntimePromptTemplateDict,
)
from .inference_config import InferenceConfig, InferenceConfigDict
from .query_transformation_configuration import QueryTransformationConfiguration, QueryTransformationConfigurationDict


class BedrockAgentRuntimeOrchestrationConfiguration(SdkBaseModel):
    prompt_template: Optional[BedrockAgentRuntimePromptTemplate] = Field(default=UNSET, alias="promptTemplate")
    inference_config: Optional[InferenceConfig] = Field(default=UNSET, alias="inferenceConfig")
    additional_model_request_fields: Optional[dict[str, dict[str, Any]]] = Field(
        default=UNSET, alias="additionalModelRequestFields"
    )
    """Additional model parameters and corresponding values not included in the textInferenceConfig structure for a
    knowledge base. This allows users to provide custom model parameters specific to the language model being used."""

    query_transformation_configuration: Optional[QueryTransformationConfiguration] = Field(
        default=UNSET, alias="queryTransformationConfiguration"
    )
    performance_config: Optional[BedrockAgentRuntimePerformanceConfiguration] = Field(
        default=UNSET, alias="performanceConfig"
    )


class BedrockAgentRuntimeOrchestrationConfigurationDict(TypedDict):
    prompt_template: NotRequired[BedrockAgentRuntimePromptTemplateDict]
    inference_config: NotRequired[InferenceConfigDict]
    additional_model_request_fields: NotRequired[dict[str, dict[str, Any]]]
    query_transformation_configuration: NotRequired[QueryTransformationConfigurationDict]
    performance_config: NotRequired[BedrockAgentRuntimePerformanceConfigurationDict]
