from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_s3_location import (
    BedrockAgentcoreControlS3Location,
    BedrockAgentcoreControlS3LocationDict,
)


class CodeAmazonBedrockRuntimesApi(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[BedrockAgentcoreControlS3Location] = UNSET


class CodeAmazonBedrockRuntimesApiDict(TypedDict):
    s3: NotRequired[BedrockAgentcoreControlS3LocationDict]
