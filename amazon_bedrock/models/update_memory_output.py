from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_memory_amazon_bedrock_operations_api import (
    BedrockAgentcoreControlMemoryAmazonBedrockOperationsApi,
    BedrockAgentcoreControlMemoryAmazonBedrockOperationsApiDict,
)


class UpdateMemoryOutput(SdkBaseModel):
    memory: Optional[BedrockAgentcoreControlMemoryAmazonBedrockOperationsApi] = UNSET


class UpdateMemoryOutputDict(TypedDict):
    memory: NotRequired[BedrockAgentcoreControlMemoryAmazonBedrockOperationsApiDict]
