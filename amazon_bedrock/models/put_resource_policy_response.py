from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutResourcePolicyResponse(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The ARN of the Bedrock resource to which this resource policy applies."""


class PutResourcePolicyResponseDict(TypedDict):
    resource_arn: NotRequired[str]
