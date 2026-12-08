from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_resource_location import (
    BedrockAgentcoreControlResourceLocation,
    BedrockAgentcoreControlResourceLocationDict,
)
from .enums.type_amazon_bedrock_browsers_api import TypeAmazonBedrockBrowsersApiOrStr


class BedrockAgentcoreControlBrowserEnterprisePolicy(SdkBaseModel):
    location: BedrockAgentcoreControlResourceLocation
    """Exactly one member is set."""

    type_: Optional[TypeAmazonBedrockBrowsersApiOrStr] = Field(default=UNSET, alias="type")
    """The type of browser enterprise policy. Available values are MANAGED and RECOMMENDED."""


class BedrockAgentcoreControlBrowserEnterprisePolicyDict(TypedDict):
    location: BedrockAgentcoreControlResourceLocationDict
    type_: NotRequired[TypeAmazonBedrockBrowsersApiOrStr]
