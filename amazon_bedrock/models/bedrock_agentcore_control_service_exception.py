from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlServiceException(SdkBaseModel):
    message: Optional[str] = UNSET


class BedrockAgentcoreControlServiceExceptionDict(TypedDict):
    message: NotRequired[str]
