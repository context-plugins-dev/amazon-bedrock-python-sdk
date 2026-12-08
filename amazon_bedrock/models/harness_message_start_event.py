from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.role_amazon_bedrock_harnesses_api import RoleAmazonBedrockHarnessesApiOrStr


class HarnessMessageStartEvent(SdkBaseModel):
    role: RoleAmazonBedrockHarnessesApiOrStr
    """The role of the message sender."""


class HarnessMessageStartEventDict(TypedDict):
    role: RoleAmazonBedrockHarnessesApiOrStr
