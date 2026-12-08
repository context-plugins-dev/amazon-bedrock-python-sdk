from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_traces_config import AgentTracesConfig, AgentTracesConfigDict
from .tool_description_source import ToolDescriptionSource, ToolDescriptionSourceDict


class ToolDescriptionRecommendationConfig(SdkBaseModel):
    tool_description: ToolDescriptionSource = Field(alias="toolDescription")
    """Exactly one member is set."""

    agent_traces: AgentTracesConfig = Field(alias="agentTraces")
    """Exactly one member is set."""


class ToolDescriptionRecommendationConfigDict(TypedDict):
    tool_description: ToolDescriptionSourceDict
    agent_traces: AgentTracesConfigDict
