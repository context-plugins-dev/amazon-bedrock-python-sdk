from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_delete_agent_runtime_endpoint_response import StatusDeleteAgentRuntimeEndpointResponseOrStr


class DeleteAgentRuntimeEndpointResponse(SdkBaseModel):
    status: StatusDeleteAgentRuntimeEndpointResponseOrStr
    """The current status of the AgentCore Runtime endpoint deletion."""

    agent_runtime_id: Optional[str] = Field(default=UNSET, alias="agentRuntimeId")
    """The unique identifier of the AgentCore Runtime."""

    endpoint_name: Optional[str] = Field(default=UNSET, alias="endpointName")
    """The name of the AgentCore Runtime endpoint."""


class DeleteAgentRuntimeEndpointResponseDict(TypedDict):
    status: StatusDeleteAgentRuntimeEndpointResponseOrStr
    agent_runtime_id: NotRequired[str]
    endpoint_name: NotRequired[str]
