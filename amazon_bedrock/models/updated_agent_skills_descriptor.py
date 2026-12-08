from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .updated_agent_skills_descriptor_fields import (
    UpdatedAgentSkillsDescriptorFields,
    UpdatedAgentSkillsDescriptorFieldsDict,
)


class UpdatedAgentSkillsDescriptor(SdkBaseModel):
    optional_value: Optional[UpdatedAgentSkillsDescriptorFields] = Field(default=UNSET, alias="optionalValue")


class UpdatedAgentSkillsDescriptorDict(TypedDict):
    optional_value: NotRequired[UpdatedAgentSkillsDescriptorFieldsDict]
