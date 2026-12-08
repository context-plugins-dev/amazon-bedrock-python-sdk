from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format_amazon_bedrock_sessions_api import FormatAmazonBedrockSessionsApiOrStr


class ScreenshotArguments(SdkBaseModel):
    format: Optional[FormatAmazonBedrockSessionsApiOrStr] = UNSET
    """The image format for the screenshot. Defaults to PNG."""


class ScreenshotArgumentsDict(TypedDict):
    format: NotRequired[FormatAmazonBedrockSessionsApiOrStr]
