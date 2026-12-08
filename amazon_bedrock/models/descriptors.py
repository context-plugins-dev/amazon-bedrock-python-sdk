from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .a2_a_descriptor import A2ADescriptor, A2ADescriptorDict
from .agent_skills_descriptor import AgentSkillsDescriptor, AgentSkillsDescriptorDict
from .custom_descriptor import CustomDescriptor, CustomDescriptorDict
from .mcp_descriptor import McpDescriptor, McpDescriptorDict


class Descriptors(SdkBaseModel):
    mcp: Optional[McpDescriptor] = UNSET
    a2a: Optional[A2ADescriptor] = UNSET
    custom: Optional[CustomDescriptor] = UNSET
    agent_skills: Optional[AgentSkillsDescriptor] = Field(default=UNSET, alias="agentSkills")


class DescriptorsDict(TypedDict):
    mcp: NotRequired[McpDescriptorDict]
    a2a: NotRequired[A2ADescriptorDict]
    custom: NotRequired[CustomDescriptorDict]
    agent_skills: NotRequired[AgentSkillsDescriptorDict]
