from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_runtime_endpoints_api import StatusAmazonBedrockRuntimeEndpointsApiOrStr


class AgentRuntimeEndpoint(SdkBaseModel):
    name: str
    """The name of the agent runtime endpoint."""

    live_version: Optional[str] = Field(default=UNSET, alias="liveVersion")
    """The live version of the agent runtime endpoint. This is the version that is currently serving requests."""

    target_version: Optional[str] = Field(default=UNSET, alias="targetVersion")
    """The target version of the agent runtime endpoint. This is the version that the endpoint is being updated to."""

    agent_runtime_endpoint_arn: str = Field(alias="agentRuntimeEndpointArn")
    """The Amazon Resource Name (ARN) of the agent runtime endpoint."""

    agent_runtime_arn: str = Field(alias="agentRuntimeArn")
    """The Amazon Resource Name (ARN) of the agent runtime associated with the endpoint."""

    status: StatusAmazonBedrockRuntimeEndpointsApiOrStr
    """The current status of the agent runtime endpoint."""

    id: str
    """The unique identifier of the agent runtime endpoint."""

    description: Optional[str] = UNSET
    """The description of the agent runtime endpoint."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the agent runtime endpoint was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the agent runtime endpoint was last updated."""


class AgentRuntimeEndpointDict(TypedDict):
    name: str
    live_version: NotRequired[str]
    target_version: NotRequired[str]
    agent_runtime_endpoint_arn: str
    agent_runtime_arn: str
    status: StatusAmazonBedrockRuntimeEndpointsApiOrStr
    id: str
    description: NotRequired[str]
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
