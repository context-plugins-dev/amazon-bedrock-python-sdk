from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_s3_location import BedrockAgentRuntimeS3Location, BedrockAgentRuntimeS3LocationDict


class BedrockAgentRuntimeImageSource(SdkBaseModel):
    """Exactly one member is set."""

    bytes_: Optional[str] = Field(default=UNSET, alias="bytes")
    """The raw image bytes for the image. If you use an Amazon Web Services SDK, you don't need to encode the image
    bytes in base64."""

    s3_location: Optional[BedrockAgentRuntimeS3Location] = Field(default=UNSET, alias="s3Location")


class BedrockAgentRuntimeImageSourceDict(TypedDict):
    bytes_: NotRequired[str]
    s3_location: NotRequired[BedrockAgentRuntimeS3LocationDict]
