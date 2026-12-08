from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_variant_sefglx import StatusVariantSefglxOrStr


class CreateAgentRuntimeEndpointResponse(SdkBaseModel):
    target_version: str = Field(alias="targetVersion")
    """The target version of the AgentCore Runtime for the endpoint."""

    agent_runtime_endpoint_arn: str = Field(alias="agentRuntimeEndpointArn")
    """The Amazon Resource Name (ARN) of the AgentCore Runtime endpoint."""

    agent_runtime_arn: str = Field(alias="agentRuntimeArn")
    """The Amazon Resource Name (ARN) of the AgentCore Runtime."""

    agent_runtime_id: Optional[str] = Field(default=UNSET, alias="agentRuntimeId")
    """The unique identifier of the AgentCore Runtime."""

    endpoint_name: Optional[str] = Field(default=UNSET, alias="endpointName")
    """The name of the AgentCore Runtime endpoint."""

    status: StatusVariantSefglxOrStr
    """The current status of the AgentCore Runtime endpoint."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the AgentCore Runtime endpoint was created."""


class CreateAgentRuntimeEndpointResponseDict(TypedDict):
    target_version: str
    agent_runtime_endpoint_arn: str
    agent_runtime_arn: str
    agent_runtime_id: NotRequired[str]
    endpoint_name: NotRequired[str]
    status: StatusVariantSefglxOrStr
    created_at: RFC3339DateTime
