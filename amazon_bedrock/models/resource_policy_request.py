from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourcePolicyRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the Bedrock resource to which this resource policy applies."""

    resource_policy: str = Field(alias="resourcePolicy")
    """The JSON string representing the Bedrock resource policy."""


class ResourcePolicyRequestDict(TypedDict):
    resource_arn: str
    resource_policy: str
