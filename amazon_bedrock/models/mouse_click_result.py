from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_bedrock_sessions_api import StatusAmazonBedrockSessionsApiOrStr


class MouseClickResult(SdkBaseModel):
    status: StatusAmazonBedrockSessionsApiOrStr
    """The status of the action execution."""

    error: Optional[str] = UNSET
    """The error message. Present only when the action failed."""


class MouseClickResultDict(TypedDict):
    status: StatusAmazonBedrockSessionsApiOrStr
    error: NotRequired[str]
