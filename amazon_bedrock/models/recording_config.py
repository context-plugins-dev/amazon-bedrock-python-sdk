from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_s3_location import (
    BedrockAgentcoreControlS3Location,
    BedrockAgentcoreControlS3LocationDict,
)


class RecordingConfig(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    """Indicates whether recording is enabled for the browser. When set to true, browser sessions are recorded."""

    s3_location: Optional[BedrockAgentcoreControlS3Location] = Field(default=UNSET, alias="s3Location")


class RecordingConfigDict(TypedDict):
    enabled: NotRequired[bool]
    s3_location: NotRequired[BedrockAgentcoreControlS3LocationDict]
