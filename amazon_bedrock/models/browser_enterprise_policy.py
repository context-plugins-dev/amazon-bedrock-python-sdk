from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_bedrock_sessions_api import TypeAmazonBedrockSessionsApiOrStr
from .resource_location import ResourceLocation, ResourceLocationDict


class BrowserEnterprisePolicy(SdkBaseModel):
    location: ResourceLocation
    """Exactly one member is set."""

    type_: Optional[TypeAmazonBedrockSessionsApiOrStr] = Field(default=UNSET, alias="type")
    """The enterprise policy type. See BrowserEnterprisePolicyType."""


class BrowserEnterprisePolicyDict(TypedDict):
    location: ResourceLocationDict
    type_: NotRequired[TypeAmazonBedrockSessionsApiOrStr]
