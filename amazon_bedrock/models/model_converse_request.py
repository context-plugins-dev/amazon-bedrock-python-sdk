from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_runtime_guardrail_configuration import (
    BedrockRuntimeGuardrailConfiguration,
    BedrockRuntimeGuardrailConfigurationDict,
)
from .bedrock_runtime_inference_configuration import (
    BedrockRuntimeInferenceConfiguration,
    BedrockRuntimeInferenceConfigurationDict,
)
from .bedrock_runtime_performance_configuration import (
    BedrockRuntimePerformanceConfiguration,
    BedrockRuntimePerformanceConfigurationDict,
)
from .message import Message, MessageDict
from .output_config import OutputConfig, OutputConfigDict
from .prompt_variable_values import PromptVariableValues, PromptVariableValuesDict
from .service_tier import ServiceTier, ServiceTierDict
from .system_content_block import SystemContentBlock, SystemContentBlockDict
from .tool_configuration import ToolConfiguration, ToolConfigurationDict


class ModelConverseRequest(SdkBaseModel):
    messages: Optional[list[Message]] = UNSET
    """The messages that you want to send to the model."""

    system: Optional[list[SystemContentBlock]] = UNSET
    """A prompt that provides instructions or context to the model about the task it should perform, or the persona it
    should adopt during the conversation."""

    inference_config: Optional[BedrockRuntimeInferenceConfiguration] = Field(default=UNSET, alias="inferenceConfig")
    tool_config: Optional[ToolConfiguration] = Field(default=UNSET, alias="toolConfig")
    guardrail_config: Optional[BedrockRuntimeGuardrailConfiguration] = Field(default=UNSET, alias="guardrailConfig")
    additional_model_request_fields: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="additionalModelRequestFields"
    )
    """Additional inference parameters that the model supports, beyond the base set of inference parameters that
    Converse and ConverseStream support in the inferenceConfig field. For more information, see Model parameters."""

    prompt_variables: Optional[dict[str, PromptVariableValues]] = Field(default=UNSET, alias="promptVariables")
    """Contains a map of variables in a prompt from Prompt management to objects containing the values to fill in for
    them when running model invocation. This field is ignored if you don't specify a prompt resource in the modelId
    field."""

    additional_model_response_field_paths: Optional[list[str]] = Field(
        default=UNSET, alias="additionalModelResponseFieldPaths"
    )
    """Additional model parameters field paths to return in the response. Converse and ConverseStream return the
    requested fields as a JSON Pointer object in the additionalModelResponseFields field. The following is example JSON
    for additionalModelResponseFieldPaths. [ "/stop_sequence" ] For information about the JSON Pointer syntax, see the
    Internet Engineering Task Force (IETF) documentation. Converse and ConverseStream reject an empty JSON Pointer or
    incorrectly structured JSON Pointer with a 400 error code. if the JSON Pointer is valid, but the requested field is
    not in the model response, it is"""

    request_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="requestMetadata")
    """Key-value pairs that you can use to filter invocation logs."""

    performance_config: Optional[BedrockRuntimePerformanceConfiguration] = Field(
        default=UNSET, alias="performanceConfig"
    )
    service_tier: Optional[ServiceTier] = Field(default=UNSET, alias="serviceTier")
    output_config: Optional[OutputConfig] = Field(default=UNSET, alias="outputConfig")


class ModelConverseRequestDict(TypedDict):
    messages: NotRequired[list[MessageDict]]
    system: NotRequired[list[SystemContentBlockDict]]
    inference_config: NotRequired[BedrockRuntimeInferenceConfigurationDict]
    tool_config: NotRequired[ToolConfigurationDict]
    guardrail_config: NotRequired[BedrockRuntimeGuardrailConfigurationDict]
    additional_model_request_fields: NotRequired[dict[str, Any]]
    prompt_variables: NotRequired[dict[str, PromptVariableValuesDict]]
    additional_model_response_field_paths: NotRequired[list[str]]
    request_metadata: NotRequired[dict[str, str]]
    performance_config: NotRequired[BedrockRuntimePerformanceConfigurationDict]
    service_tier: NotRequired[ServiceTierDict]
    output_config: NotRequired[OutputConfigDict]
