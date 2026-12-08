from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_s3_location import BedrockAgentcoreS3Location, BedrockAgentcoreS3LocationDict


class ResourceLocation(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[BedrockAgentcoreS3Location] = UNSET


class ResourceLocationDict(TypedDict):
    s3: NotRequired[BedrockAgentcoreS3LocationDict]
