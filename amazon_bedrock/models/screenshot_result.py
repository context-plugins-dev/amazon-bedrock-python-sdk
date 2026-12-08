from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_bedrock_sessions_api import StatusAmazonBedrockSessionsApiOrStr


class ScreenshotResult(SdkBaseModel):
    status: StatusAmazonBedrockSessionsApiOrStr
    """The status of the action execution."""

    error: Optional[str] = UNSET
    """The error message. Present only when the action failed."""

    data: Optional[str] = UNSET
    """The base64-encoded image data. Present only when the action succeeded."""


class ScreenshotResultDict(TypedDict):
    status: StatusAmazonBedrockSessionsApiOrStr
    error: NotRequired[str]
    data: NotRequired[str]
