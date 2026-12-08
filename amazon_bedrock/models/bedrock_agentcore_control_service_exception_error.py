from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlServiceExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class BedrockAgentcoreControlServiceExceptionErrorDict(TypedDict):
    message: NotRequired[str]
