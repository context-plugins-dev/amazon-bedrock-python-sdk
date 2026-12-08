from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_delete_agent_runtime_response import StatusDeleteAgentRuntimeResponseOrStr


class DeleteAgentRuntimeResponse(SdkBaseModel):
    status: StatusDeleteAgentRuntimeResponseOrStr
    """The current status of the AgentCore Runtime deletion."""

    agent_runtime_id: Optional[str] = Field(default=UNSET, alias="agentRuntimeId")
    """The unique identifier of the AgentCore Runtime."""

    agent_runtime_version: Optional[str] = Field(default=UNSET, alias="agentRuntimeVersion")
    """The version of the AgentCore Runtime that was deleted. This value is present only when you delete a single
    version."""


class DeleteAgentRuntimeResponseDict(TypedDict):
    status: StatusDeleteAgentRuntimeResponseOrStr
    agent_runtime_id: NotRequired[str]
    agent_runtime_version: NotRequired[str]
