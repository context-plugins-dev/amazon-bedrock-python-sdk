from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_knowledge_base import AgentKnowledgeBase, AgentKnowledgeBaseDict


class AssociateAgentKnowledgeBaseResponse(SdkBaseModel):
    agent_knowledge_base: AgentKnowledgeBase = Field(alias="agentKnowledgeBase")


class AssociateAgentKnowledgeBaseResponseDict(TypedDict):
    agent_knowledge_base: AgentKnowledgeBaseDict
