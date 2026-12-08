from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockAgentPutResourcePolicyResponse(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the knowledge base that the resource policy was attached to."""

    revision_id: str = Field(alias="revisionId")
    """The revision identifier of the resource policy. Use this value in the expectedRevisionId field of a subsequent
    PutResourcePolicy or DeleteResourcePolicy request."""


class BedrockAgentPutResourcePolicyResponseDict(TypedDict):
    resource_arn: str
    revision_id: str
