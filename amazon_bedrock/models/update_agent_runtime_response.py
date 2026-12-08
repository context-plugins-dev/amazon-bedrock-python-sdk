from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_update_agent_runtime_response import StatusUpdateAgentRuntimeResponseOrStr
from .workload_identity_details import WorkloadIdentityDetails, WorkloadIdentityDetailsDict


class UpdateAgentRuntimeResponse(SdkBaseModel):
    agent_runtime_arn: str = Field(alias="agentRuntimeArn")
    """The Amazon Resource Name (ARN) of the updated AgentCore Runtime."""

    agent_runtime_id: str = Field(alias="agentRuntimeId")
    """The unique identifier of the updated AgentCore Runtime."""

    workload_identity_details: Optional[WorkloadIdentityDetails] = Field(default=UNSET, alias="workloadIdentityDetails")
    agent_runtime_version: str = Field(alias="agentRuntimeVersion")
    """The version of the updated AgentCore Runtime."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the AgentCore Runtime was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the AgentCore Runtime was last updated."""

    status: StatusUpdateAgentRuntimeResponseOrStr
    """The current status of the updated AgentCore Runtime."""


class UpdateAgentRuntimeResponseDict(TypedDict):
    agent_runtime_arn: str
    agent_runtime_id: str
    workload_identity_details: NotRequired[WorkloadIdentityDetailsDict]
    agent_runtime_version: str
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
    status: StatusUpdateAgentRuntimeResponseOrStr
