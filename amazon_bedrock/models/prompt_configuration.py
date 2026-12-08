from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_inference_configuration import (
    BedrockAgentInferenceConfiguration,
    BedrockAgentInferenceConfigurationDict,
)
from .enums.parser_mode import ParserModeOrStr
from .enums.prompt_creation_mode import PromptCreationModeOrStr
from .enums.prompt_state import PromptStateOrStr
from .enums.prompt_type import PromptTypeOrStr


class PromptConfiguration(SdkBaseModel):
    prompt_type: Optional[PromptTypeOrStr] = Field(default=UNSET, alias="promptType")
    """The step in the agent sequence that this prompt configuration applies to."""

    prompt_creation_mode: Optional[PromptCreationModeOrStr] = Field(default=UNSET, alias="promptCreationMode")
    """Specifies whether to override the default prompt template for this promptType. Set this value to OVERRIDDEN to
    use the prompt that you provide in the basePromptTemplate. If you leave it as DEFAULT, the agent uses a default
    prompt template."""

    prompt_state: Optional[PromptStateOrStr] = Field(default=UNSET, alias="promptState")
    """Specifies whether to allow the agent to carry out the step specified in the promptType. If you set this value to
    DISABLED, the agent skips that step. The default state for each promptType is as follows. PRE_PROCESSING – DISABLED
    ORCHESTRATION – ENABLED KNOWLEDGE_BASE_RESPONSE_GENERATION – ENABLED POST_PROCESSING – DISABLED"""

    base_prompt_template: Optional[str] = Field(default=UNSET, alias="basePromptTemplate")
    """Defines the prompt template with which to replace the default prompt template. You can use placeholder variables
    in the base prompt template to customize the prompt. For more information, see Prompt template placeholder
    variables. For more information, see Configure the prompt templates."""

    inference_configuration: Optional[BedrockAgentInferenceConfiguration] = Field(
        default=UNSET, alias="inferenceConfiguration"
    )
    parser_mode: Optional[ParserModeOrStr] = Field(default=UNSET, alias="parserMode")
    """Specifies whether to override the default parser Lambda function when parsing the raw foundation model output in
    the part of the agent sequence defined by the promptType. If you set the field as OVERRIDDEN, the overrideLambda
    field in the PromptOverrideConfiguration must be specified with the ARN of a Lambda function."""

    foundation_model: Optional[str] = Field(default=UNSET, alias="foundationModel")
    """The agent's foundation model."""

    additional_model_request_fields: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="additionalModelRequestFields"
    )
    """If the Converse or ConverseStream operations support the model, additionalModelRequestFields contains additional
    inference parameters, beyond the base set of inference parameters in the inferenceConfiguration field. For more
    information, see Inference request parameters and response fields for foundation models in the Amazon Bedrock user
    guide."""


class PromptConfigurationDict(TypedDict):
    prompt_type: NotRequired[PromptTypeOrStr]
    prompt_creation_mode: NotRequired[PromptCreationModeOrStr]
    prompt_state: NotRequired[PromptStateOrStr]
    base_prompt_template: NotRequired[str]
    inference_configuration: NotRequired[BedrockAgentInferenceConfigurationDict]
    parser_mode: NotRequired[ParserModeOrStr]
    foundation_model: NotRequired[str]
    additional_model_request_fields: NotRequired[dict[str, Any]]
