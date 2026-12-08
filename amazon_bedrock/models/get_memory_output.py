from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_agentcore_control_memory_amazon_bedrock_operations_api import (
    BedrockAgentcoreControlMemoryAmazonBedrockOperationsApi,
    BedrockAgentcoreControlMemoryAmazonBedrockOperationsApiDict,
)


class GetMemoryOutput(SdkBaseModel):
    memory: BedrockAgentcoreControlMemoryAmazonBedrockOperationsApi


class GetMemoryOutputDict(TypedDict):
    memory: BedrockAgentcoreControlMemoryAmazonBedrockOperationsApiDict
