from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.role_amazon_bedrock_harnesses_api import RoleAmazonBedrockHarnessesApiOrStr
from .harness_content_block import HarnessContentBlock, HarnessContentBlockDict


class HarnessMessage(SdkBaseModel):
    role: RoleAmazonBedrockHarnessesApiOrStr
    """The role of the message sender."""

    content: list[HarnessContentBlock]
    """The content blocks of the message."""


class HarnessMessageDict(TypedDict):
    role: RoleAmazonBedrockHarnessesApiOrStr
    content: list[HarnessContentBlockDict]
