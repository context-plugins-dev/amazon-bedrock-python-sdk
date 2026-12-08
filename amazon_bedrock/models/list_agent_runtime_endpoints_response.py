from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_runtime_endpoint import AgentRuntimeEndpoint, AgentRuntimeEndpointDict


class ListAgentRuntimeEndpointsResponse(SdkBaseModel):
    runtime_endpoints: list[AgentRuntimeEndpoint] = Field(alias="runtimeEndpoints")
    """The list of AgentCore Runtime endpoints."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results."""


class ListAgentRuntimeEndpointsResponseDict(TypedDict):
    runtime_endpoints: list[AgentRuntimeEndpointDict]
    next_token: NotRequired[str]
