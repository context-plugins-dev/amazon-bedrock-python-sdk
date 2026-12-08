from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlThrottledExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class BedrockAgentcoreControlThrottledExceptionErrorDict(TypedDict):
    message: NotRequired[str]
