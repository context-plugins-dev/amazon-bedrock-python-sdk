from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .updated_skill_definition import UpdatedSkillDefinition, UpdatedSkillDefinitionDict
from .updated_skill_md_definition import UpdatedSkillMdDefinition, UpdatedSkillMdDefinitionDict


class UpdatedAgentSkillsDescriptorFields(SdkBaseModel):
    skill_md: Optional[UpdatedSkillMdDefinition] = Field(default=UNSET, alias="skillMd")
    skill_definition: Optional[UpdatedSkillDefinition] = Field(default=UNSET, alias="skillDefinition")


class UpdatedAgentSkillsDescriptorFieldsDict(TypedDict):
    skill_md: NotRequired[UpdatedSkillMdDefinitionDict]
    skill_definition: NotRequired[UpdatedSkillDefinitionDict]
