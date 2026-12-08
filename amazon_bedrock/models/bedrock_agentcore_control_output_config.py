from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_agentcore_control_cloud_watch_output_config import (
    BedrockAgentcoreControlCloudWatchOutputConfig,
    BedrockAgentcoreControlCloudWatchOutputConfigDict,
)


class BedrockAgentcoreControlOutputConfig(SdkBaseModel):
    cloud_watch_config: BedrockAgentcoreControlCloudWatchOutputConfig = Field(alias="cloudWatchConfig")


class BedrockAgentcoreControlOutputConfigDict(TypedDict):
    cloud_watch_config: BedrockAgentcoreControlCloudWatchOutputConfigDict
