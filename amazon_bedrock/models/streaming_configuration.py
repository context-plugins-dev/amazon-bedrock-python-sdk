from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StreamingConfiguration(SdkBaseModel):
    enable_response_streaming: Optional[bool] = Field(default=UNSET, alias="enableResponseStreaming")
    """Indicates whether response streaming is enabled for the gateway. When set to true, the gateway streams responses
    from targets back to the client."""


class StreamingConfigurationDict(TypedDict):
    enable_response_streaming: NotRequired[bool]
