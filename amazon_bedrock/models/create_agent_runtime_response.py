from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_variant_rybwgc import StatusVariantRybwgcOrStr
from .workload_identity_details import WorkloadIdentityDetails, WorkloadIdentityDetailsDict


class CreateAgentRuntimeResponse(SdkBaseModel):
    agent_runtime_arn: str = Field(alias="agentRuntimeArn")
    """The Amazon Resource Name (ARN) of the AgentCore Runtime."""

    workload_identity_details: Optional[WorkloadIdentityDetails] = Field(default=UNSET, alias="workloadIdentityDetails")
    agent_runtime_id: str = Field(alias="agentRuntimeId")
    """The unique identifier of the AgentCore Runtime."""

    agent_runtime_version: str = Field(alias="agentRuntimeVersion")
    """The version of the AgentCore Runtime."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the AgentCore Runtime was created."""

    status: StatusVariantRybwgcOrStr
    """The current status of the AgentCore Runtime."""


class CreateAgentRuntimeResponseDict(TypedDict):
    agent_runtime_arn: str
    workload_identity_details: NotRequired[WorkloadIdentityDetailsDict]
    agent_runtime_id: str
    agent_runtime_version: str
    created_at: RFC3339DateTime
    status: StatusVariantRybwgcOrStr
