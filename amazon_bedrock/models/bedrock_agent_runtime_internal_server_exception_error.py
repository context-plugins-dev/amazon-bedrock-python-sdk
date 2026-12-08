from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentRuntimeInternalServerExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    reason: Optional[str] = UNSET
    """The reason for the exception. If the reason is BEDROCK_MODEL_INVOCATION_SERVICE_UNAVAILABLE, the model invocation
    service is unavailable. Retry your request."""


class BedrockAgentRuntimeInternalServerExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    reason: NotRequired[str]
