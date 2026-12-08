from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_variant_sefglx import StatusVariantSefglxOrStr


class GetAgentRuntimeEndpointResponse(SdkBaseModel):
    live_version: Optional[str] = Field(default=UNSET, alias="liveVersion")
    """The currently deployed version of the AgentCore Runtime on the endpoint."""

    target_version: Optional[str] = Field(default=UNSET, alias="targetVersion")
    """The target version of the AgentCore Runtime for the endpoint."""

    agent_runtime_endpoint_arn: str = Field(alias="agentRuntimeEndpointArn")
    """The Amazon Resource Name (ARN) of the AgentCore Runtime endpoint."""

    agent_runtime_arn: str = Field(alias="agentRuntimeArn")
    """The Amazon Resource Name (ARN) of the AgentCore Runtime."""

    description: Optional[str] = UNSET
    """The description of the AgentCore Runtime endpoint."""

    status: StatusVariantSefglxOrStr
    """The current status of the AgentCore Runtime endpoint."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the AgentCore Runtime endpoint was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the AgentCore Runtime endpoint was last updated."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason for failure if the AgentCore Runtime endpoint is in a failed state."""

    name: str
    """The name of the AgentCore Runtime endpoint."""

    id: str
    """The unique identifier of the AgentCore Runtime endpoint."""


class GetAgentRuntimeEndpointResponseDict(TypedDict):
    live_version: NotRequired[str]
    target_version: NotRequired[str]
    agent_runtime_endpoint_arn: str
    agent_runtime_arn: str
    description: NotRequired[str]
    status: StatusVariantSefglxOrStr
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
    failure_reason: NotRequired[str]
    name: str
    id: str
