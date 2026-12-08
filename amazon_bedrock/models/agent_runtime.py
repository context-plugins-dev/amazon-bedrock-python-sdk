from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_runtimes_api import StatusAmazonBedrockRuntimesApiOrStr


class AgentRuntime(SdkBaseModel):
    agent_runtime_arn: str = Field(alias="agentRuntimeArn")
    """The Amazon Resource Name (ARN) of the agent runtime."""

    agent_runtime_id: str = Field(alias="agentRuntimeId")
    """The unique identifier of the agent runtime."""

    agent_runtime_version: str = Field(alias="agentRuntimeVersion")
    """The version of the agent runtime."""

    agent_runtime_name: str = Field(alias="agentRuntimeName")
    """The name of the agent runtime."""

    description: str
    """The description of the agent runtime."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the agent runtime was last updated."""

    status: StatusAmazonBedrockRuntimesApiOrStr
    """The current status of the agent runtime."""


class AgentRuntimeDict(TypedDict):
    agent_runtime_arn: str
    agent_runtime_id: str
    agent_runtime_version: str
    agent_runtime_name: str
    description: str
    last_updated_at: RFC3339DateTime
    status: StatusAmazonBedrockRuntimesApiOrStr
