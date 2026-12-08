from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentDeleteResourcePolicyResponse(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the knowledge base that the resource policy was removed from."""

    revision_id: Optional[str] = Field(default=UNSET, alias="revisionId")
    """The revision identifier after the resource policy was deleted."""


class BedrockAgentDeleteResourcePolicyResponseDict(TypedDict):
    resource_arn: str
    revision_id: NotRequired[str]
