from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_inference_configuration import (
    BedrockAgentRuntimeInferenceConfiguration,
    BedrockAgentRuntimeInferenceConfigurationDict,
)
from .enums.parser_mode_model_invocation_input import ParserModeModelInvocationInputOrStr
from .enums.prompt_creation_mode_model_invocation_input import PromptCreationModeModelInvocationInputOrStr
from .enums.type_model_invocation_input import TypeModelInvocationInputOrStr


class ModelInvocationInput(SdkBaseModel):
    trace_id: Optional[str] = Field(default=UNSET, alias="traceId")
    """The unique identifier of the trace."""

    text: Optional[str] = UNSET
    """The text that prompted the agent at this step."""

    type_: Optional[TypeModelInvocationInputOrStr] = Field(default=UNSET, alias="type")
    """The step in the agent sequence."""

    override_lambda: Optional[str] = Field(default=UNSET, alias="overrideLambda")
    """The ARN of the Lambda function to use when parsing the raw foundation model output in parts of the agent
    sequence."""

    prompt_creation_mode: Optional[PromptCreationModeModelInvocationInputOrStr] = Field(
        default=UNSET, alias="promptCreationMode"
    )
    """Specifies whether the default prompt template was OVERRIDDEN. If it was, the basePromptTemplate that was set in
    the PromptOverrideConfiguration object when the agent was created or updated is used instead."""

    inference_configuration: Optional[BedrockAgentRuntimeInferenceConfiguration] = Field(
        default=UNSET, alias="inferenceConfiguration"
    )
    parser_mode: Optional[ParserModeModelInvocationInputOrStr] = Field(default=UNSET, alias="parserMode")
    """Specifies whether to override the default parser Lambda function when parsing the raw foundation model output in
    the part of the agent sequence defined by the promptType."""

    foundation_model: Optional[str] = Field(default=UNSET, alias="foundationModel")
    """The identifier of a foundation model."""


class ModelInvocationInputDict(TypedDict):
    trace_id: NotRequired[str]
    text: NotRequired[str]
    type_: NotRequired[TypeModelInvocationInputOrStr]
    override_lambda: NotRequired[str]
    prompt_creation_mode: NotRequired[PromptCreationModeModelInvocationInputOrStr]
    inference_configuration: NotRequired[BedrockAgentRuntimeInferenceConfigurationDict]
    parser_mode: NotRequired[ParserModeModelInvocationInputOrStr]
    foundation_model: NotRequired[str]
