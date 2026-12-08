from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.knowledge_base_state import KnowledgeBaseStateOrStr


class AgentKnowledgeBase(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """The unique identifier of the agent with which the knowledge base is associated."""

    agent_version: str = Field(alias="agentVersion")
    """The version of the agent with which the knowledge base is associated."""

    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the association between the agent and the knowledge base."""

    description: str
    """The description of the association between the agent and the knowledge base."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the association between the agent and the knowledge base was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the association between the agent and the knowledge base was last updated."""

    knowledge_base_state: KnowledgeBaseStateOrStr = Field(alias="knowledgeBaseState")
    """Specifies whether to use the knowledge base or not when sending an InvokeAgent request."""


class AgentKnowledgeBaseDict(TypedDict):
    agent_id: str
    agent_version: str
    knowledge_base_id: str
    description: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    knowledge_base_state: KnowledgeBaseStateOrStr
