from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_cache_point_block import BedrockAgentCachePointBlock, BedrockAgentCachePointBlockDict
from .prompt_input_variable import PromptInputVariable, PromptInputVariableDict


class TextPromptTemplateConfiguration(SdkBaseModel):
    text: str
    """The message for the prompt."""

    cache_point: Optional[BedrockAgentCachePointBlock] = Field(default=UNSET, alias="cachePoint")
    input_variables: Optional[list[PromptInputVariable]] = Field(default=UNSET, alias="inputVariables")
    """An array of the variables in the prompt template."""


class TextPromptTemplateConfigurationDict(TypedDict):
    text: str
    cache_point: NotRequired[BedrockAgentCachePointBlockDict]
    input_variables: NotRequired[list[PromptInputVariableDict]]
