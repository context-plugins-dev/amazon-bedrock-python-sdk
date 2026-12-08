from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_update_agent_runtime_endpoint_response import StatusUpdateAgentRuntimeEndpointResponseOrStr


class UpdateAgentRuntimeEndpointResponse(SdkBaseModel):
    live_version: Optional[str] = Field(default=UNSET, alias="liveVersion")
    """The currently deployed version of the AgentCore Runtime on the endpoint."""

    target_version: Optional[str] = Field(default=UNSET, alias="targetVersion")
    """The target version of the AgentCore Runtime for the endpoint."""

    agent_runtime_endpoint_arn: str = Field(alias="agentRuntimeEndpointArn")
    """The Amazon Resource Name (ARN) of the AgentCore Runtime endpoint."""

    agent_runtime_arn: str = Field(alias="agentRuntimeArn")
    """The Amazon Resource Name (ARN) of the AgentCore Runtime."""

    status: StatusUpdateAgentRuntimeEndpointResponseOrStr
    """The current status of the updated AgentCore Runtime endpoint."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the AgentCore Runtime endpoint was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the AgentCore Runtime endpoint was last updated."""


class UpdateAgentRuntimeEndpointResponseDict(TypedDict):
    live_version: NotRequired[str]
    target_version: NotRequired[str]
    agent_runtime_endpoint_arn: str
    agent_runtime_arn: str
    status: StatusUpdateAgentRuntimeEndpointResponseOrStr
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
