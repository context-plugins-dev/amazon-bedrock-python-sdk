from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockAgentGetResourcePolicyResponse(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the knowledge base that the resource policy is associated with."""

    policy: str
    """The JSON-formatted resource policy associated with the knowledge base."""

    revision_id: str = Field(alias="revisionId")
    """The revision identifier of the resource policy."""


class BedrockAgentGetResourcePolicyResponseDict(TypedDict):
    resource_arn: str
    policy: str
    revision_id: str
