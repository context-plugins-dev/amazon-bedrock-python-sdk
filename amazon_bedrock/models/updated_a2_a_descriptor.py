from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_a2_a_descriptor import (
    BedrockAgentcoreControlA2ADescriptor,
    BedrockAgentcoreControlA2ADescriptorDict,
)


class UpdatedA2ADescriptor(SdkBaseModel):
    optional_value: Optional[BedrockAgentcoreControlA2ADescriptor] = Field(default=UNSET, alias="optionalValue")


class UpdatedA2ADescriptorDict(TypedDict):
    optional_value: NotRequired[BedrockAgentcoreControlA2ADescriptorDict]
