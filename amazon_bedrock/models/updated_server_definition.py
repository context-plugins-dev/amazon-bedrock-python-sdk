from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_server_definition import (
    BedrockAgentcoreControlServerDefinition,
    BedrockAgentcoreControlServerDefinitionDict,
)


class UpdatedServerDefinition(SdkBaseModel):
    optional_value: Optional[BedrockAgentcoreControlServerDefinition] = Field(default=UNSET, alias="optionalValue")


class UpdatedServerDefinitionDict(TypedDict):
    optional_value: NotRequired[BedrockAgentcoreControlServerDefinitionDict]
