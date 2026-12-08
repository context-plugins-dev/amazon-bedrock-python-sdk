from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_tool import BedrockAgentTool, BedrockAgentToolDict
from .tool_choice import ToolChoice, ToolChoiceDict


class BedrockAgentToolConfiguration(SdkBaseModel):
    tools: list[BedrockAgentTool]
    """An array of tools to pass to a model."""

    tool_choice: Optional[ToolChoice] = Field(default=UNSET, alias="toolChoice")
    """Exactly one member is set."""


class BedrockAgentToolConfigurationDict(TypedDict):
    tools: list[BedrockAgentToolDict]
    tool_choice: NotRequired[ToolChoiceDict]
