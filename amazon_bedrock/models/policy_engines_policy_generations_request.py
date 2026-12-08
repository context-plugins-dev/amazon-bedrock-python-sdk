from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_content import BedrockAgentcoreControlContent, BedrockAgentcoreControlContentDict
from .resource import Resource, ResourceDict


class PolicyEnginesPolicyGenerationsRequest(SdkBaseModel):
    resource: Resource
    """Exactly one member is set."""

    content: BedrockAgentcoreControlContent
    """Exactly one member is set."""

    name: str
    """A customer-assigned name for the policy generation request. This helps track and identify generation operations,
    especially when running multiple generations simultaneously."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure the idempotency of the request. The Amazon Web Services SDK
    automatically generates this token, so you don't need to provide it in most cases. If you retry a request with the
    same client token, the service returns the same response without starting a duplicate generation."""


class PolicyEnginesPolicyGenerationsRequestDict(TypedDict):
    resource: ResourceDict
    content: BedrockAgentcoreControlContentDict
    name: str
    client_token: NotRequired[str]
