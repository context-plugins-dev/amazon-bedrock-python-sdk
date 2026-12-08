from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_tools_definition import (
    BedrockAgentcoreControlToolsDefinition,
    BedrockAgentcoreControlToolsDefinitionDict,
)


class UpdatedToolsDefinition(SdkBaseModel):
    optional_value: Optional[BedrockAgentcoreControlToolsDefinition] = Field(default=UNSET, alias="optionalValue")


class UpdatedToolsDefinitionDict(TypedDict):
    optional_value: NotRequired[BedrockAgentcoreControlToolsDefinitionDict]
