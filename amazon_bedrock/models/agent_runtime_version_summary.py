from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_amazon_bedrock_operations_api import StatusAmazonBedrockOperationsApiOrStr


class AgentRuntimeVersionSummary(SdkBaseModel):
    agent_runtime_arn: str = Field(alias="agentRuntimeArn")
    """The Amazon Resource Name (ARN) of the agent runtime."""

    agent_runtime_version: str = Field(alias="agentRuntimeVersion")
    """The version of the agent runtime."""

    status: StatusAmazonBedrockOperationsApiOrStr
    """The current status of the agent runtime version."""


class AgentRuntimeVersionSummaryDict(TypedDict):
    agent_runtime_arn: str
    agent_runtime_version: str
    status: StatusAmazonBedrockOperationsApiOrStr
