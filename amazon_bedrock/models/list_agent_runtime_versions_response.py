from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_runtime import AgentRuntime, AgentRuntimeDict


class ListAgentRuntimeVersionsResponse(SdkBaseModel):
    agent_runtimes: list[AgentRuntime] = Field(alias="agentRuntimes")
    """The list of AgentCore Runtime versions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results."""


class ListAgentRuntimeVersionsResponseDict(TypedDict):
    agent_runtimes: list[AgentRuntimeDict]
    next_token: NotRequired[str]
