from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_skill_definition import (
    BedrockAgentcoreControlSkillDefinition,
    BedrockAgentcoreControlSkillDefinitionDict,
)


class UpdatedSkillDefinition(SdkBaseModel):
    optional_value: Optional[BedrockAgentcoreControlSkillDefinition] = Field(default=UNSET, alias="optionalValue")


class UpdatedSkillDefinitionDict(TypedDict):
    optional_value: NotRequired[BedrockAgentcoreControlSkillDefinitionDict]
