from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_memory import BedrockAgentcoreControlMemory, BedrockAgentcoreControlMemoryDict


class CreateMemoryOutput(SdkBaseModel):
    memory: Optional[BedrockAgentcoreControlMemory] = UNSET


class CreateMemoryOutputDict(TypedDict):
    memory: NotRequired[BedrockAgentcoreControlMemoryDict]
