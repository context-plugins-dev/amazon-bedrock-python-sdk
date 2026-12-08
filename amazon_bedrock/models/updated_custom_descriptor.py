from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_custom_descriptor import (
    BedrockAgentcoreControlCustomDescriptor,
    BedrockAgentcoreControlCustomDescriptorDict,
)


class UpdatedCustomDescriptor(SdkBaseModel):
    optional_value: Optional[BedrockAgentcoreControlCustomDescriptor] = Field(default=UNSET, alias="optionalValue")


class UpdatedCustomDescriptorDict(TypedDict):
    optional_value: NotRequired[BedrockAgentcoreControlCustomDescriptorDict]
