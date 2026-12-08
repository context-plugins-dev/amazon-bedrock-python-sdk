from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .updated_a2_a_descriptor import UpdatedA2ADescriptor, UpdatedA2ADescriptorDict
from .updated_agent_skills_descriptor import UpdatedAgentSkillsDescriptor, UpdatedAgentSkillsDescriptorDict
from .updated_custom_descriptor import UpdatedCustomDescriptor, UpdatedCustomDescriptorDict
from .updated_mcp_descriptor import UpdatedMcpDescriptor, UpdatedMcpDescriptorDict


class UpdatedDescriptorsUnion(SdkBaseModel):
    mcp: Optional[UpdatedMcpDescriptor] = UNSET
    a2a: Optional[UpdatedA2ADescriptor] = UNSET
    custom: Optional[UpdatedCustomDescriptor] = UNSET
    agent_skills: Optional[UpdatedAgentSkillsDescriptor] = Field(default=UNSET, alias="agentSkills")


class UpdatedDescriptorsUnionDict(TypedDict):
    mcp: NotRequired[UpdatedMcpDescriptorDict]
    a2a: NotRequired[UpdatedA2ADescriptorDict]
    custom: NotRequired[UpdatedCustomDescriptorDict]
    agent_skills: NotRequired[UpdatedAgentSkillsDescriptorDict]
