from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_skill_md_definition import (
    BedrockAgentcoreControlSkillMdDefinition,
    BedrockAgentcoreControlSkillMdDefinitionDict,
)


class UpdatedSkillMdDefinition(SdkBaseModel):
    optional_value: Optional[BedrockAgentcoreControlSkillMdDefinition] = Field(default=UNSET, alias="optionalValue")


class UpdatedSkillMdDefinitionDict(TypedDict):
    optional_value: NotRequired[BedrockAgentcoreControlSkillMdDefinitionDict]
