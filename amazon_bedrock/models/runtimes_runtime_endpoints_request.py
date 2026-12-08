from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RuntimesRuntimeEndpointsRequest(SdkBaseModel):
    name: str
    """The name of the AgentCore Runtime endpoint."""

    agent_runtime_version: Optional[str] = Field(default=UNSET, alias="agentRuntimeVersion")
    """The version of the AgentCore Runtime to use for the endpoint."""

    description: Optional[str] = UNSET
    """The description of the AgentCore Runtime endpoint."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to assign to the agent runtime endpoint. Tags enable you to categorize your
    resources in different ways, for example, by purpose, owner, or environment."""


class RuntimesRuntimeEndpointsRequestDict(TypedDict):
    name: str
    agent_runtime_version: NotRequired[str]
    description: NotRequired[str]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
