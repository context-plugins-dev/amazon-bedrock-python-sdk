from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AgentFlowNodeConfiguration(SdkBaseModel):
    agent_alias_arn: str = Field(alias="agentAliasArn")
    """The Amazon Resource Name (ARN) of the alias of the agent to invoke."""


class AgentFlowNodeConfigurationDict(TypedDict):
    agent_alias_arn: str
