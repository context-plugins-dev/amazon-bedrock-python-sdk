from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpoint(SdkBaseModel):
    agent_runtime_version: Optional[str] = Field(default=UNSET, alias="agentRuntimeVersion")
    """The updated version of the AgentCore Runtime for the endpoint."""

    description: Optional[str] = UNSET
    """The updated description of the AgentCore Runtime endpoint."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request."""


class RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpointDict(TypedDict):
    agent_runtime_version: NotRequired[str]
    description: NotRequired[str]
    client_token: NotRequired[str]
