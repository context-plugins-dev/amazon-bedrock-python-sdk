from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .skill_definition import SkillDefinition, SkillDefinitionDict
from .skill_md_definition import SkillMdDefinition, SkillMdDefinitionDict


class AgentSkillsDescriptor(SdkBaseModel):
    skill_md: SkillMdDefinition = Field(alias="skillMd")
    skill_definition: Optional[SkillDefinition] = Field(default=UNSET, alias="skillDefinition")


class AgentSkillsDescriptorDict(TypedDict):
    skill_md: SkillMdDefinitionDict
    skill_definition: NotRequired[SkillDefinitionDict]
