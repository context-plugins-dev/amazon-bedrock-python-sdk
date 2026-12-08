from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreServiceUnavailableExceptionError(SdkBaseModel):
    message: str
    """A message that describes the error."""

    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The number of seconds to wait before you retry the request."""


class BedrockAgentcoreServiceUnavailableExceptionErrorDict(TypedDict):
    message: str
    retry_after_seconds: NotRequired[int]
