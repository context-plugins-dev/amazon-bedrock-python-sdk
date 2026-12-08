from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PromptAgentResource(SdkBaseModel):
    agent_identifier: str = Field(alias="agentIdentifier")
    """The ARN of the agent with which to use the prompt."""


class PromptAgentResourceDict(TypedDict):
    agent_identifier: str
