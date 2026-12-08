from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_message import BedrockAgentMessage, BedrockAgentMessageDict
from .bedrock_agent_system_content_block import BedrockAgentSystemContentBlock, BedrockAgentSystemContentBlockDict
from .bedrock_agent_tool_configuration import BedrockAgentToolConfiguration, BedrockAgentToolConfigurationDict
from .prompt_input_variable import PromptInputVariable, PromptInputVariableDict


class ChatPromptTemplateConfiguration(SdkBaseModel):
    messages: list[BedrockAgentMessage]
    """Contains messages in the chat for the prompt."""

    system: Optional[list[BedrockAgentSystemContentBlock]] = UNSET
    """Contains system prompts to provide context to the model or to describe how it should behave."""

    input_variables: Optional[list[PromptInputVariable]] = Field(default=UNSET, alias="inputVariables")
    """An array of the variables in the prompt template."""

    tool_configuration: Optional[BedrockAgentToolConfiguration] = Field(default=UNSET, alias="toolConfiguration")


class ChatPromptTemplateConfigurationDict(TypedDict):
    messages: list[BedrockAgentMessageDict]
    system: NotRequired[list[BedrockAgentSystemContentBlockDict]]
    input_variables: NotRequired[list[PromptInputVariableDict]]
    tool_configuration: NotRequired[BedrockAgentToolConfigurationDict]
