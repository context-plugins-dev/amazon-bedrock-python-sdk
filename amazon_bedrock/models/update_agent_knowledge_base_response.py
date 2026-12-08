from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_knowledge_base import AgentKnowledgeBase, AgentKnowledgeBaseDict


class UpdateAgentKnowledgeBaseResponse(SdkBaseModel):
    agent_knowledge_base: AgentKnowledgeBase = Field(alias="agentKnowledgeBase")


class UpdateAgentKnowledgeBaseResponseDict(TypedDict):
    agent_knowledge_base: AgentKnowledgeBaseDict
