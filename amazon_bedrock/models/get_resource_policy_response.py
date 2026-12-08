from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetResourcePolicyResponse(SdkBaseModel):
    resource_policy: Optional[str] = Field(default=UNSET, alias="resourcePolicy")
    """The JSON string representing the Bedrock resource policy."""


class GetResourcePolicyResponseDict(TypedDict):
    resource_policy: NotRequired[str]
