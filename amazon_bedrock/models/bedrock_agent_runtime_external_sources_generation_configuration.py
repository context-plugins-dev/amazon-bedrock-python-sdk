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
from .guardrail_configuration import GuardrailConfiguration, GuardrailConfigurationDict
from .inference_config import InferenceConfig, InferenceConfigDict


class BedrockAgentRuntimeExternalSourcesGenerationConfiguration(SdkBaseModel):
    prompt_template: Optional[BedrockAgentRuntimePromptTemplate] = Field(default=UNSET, alias="promptTemplate")
    guardrail_configuration: Optional[GuardrailConfiguration] = Field(default=UNSET, alias="guardrailConfiguration")
    inference_config: Optional[InferenceConfig] = Field(default=UNSET, alias="inferenceConfig")
    additional_model_request_fields: Optional[dict[str, dict[str, Any]]] = Field(
        default=UNSET, alias="additionalModelRequestFields"
    )
    """Additional model parameters and their corresponding values not included in the textInferenceConfig structure for
    an external source. Takes in custom model parameters specific to the language model being used."""

    performance_config: Optional[BedrockAgentRuntimePerformanceConfiguration] = Field(
        default=UNSET, alias="performanceConfig"
    )


class BedrockAgentRuntimeExternalSourcesGenerationConfigurationDict(TypedDict):
    prompt_template: NotRequired[BedrockAgentRuntimePromptTemplateDict]
    guardrail_configuration: NotRequired[GuardrailConfigurationDict]
    inference_config: NotRequired[InferenceConfigDict]
    additional_model_request_fields: NotRequired[dict[str, dict[str, Any]]]
    performance_config: NotRequired[BedrockAgentRuntimePerformanceConfigurationDict]
