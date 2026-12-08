from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.knowledge_base_state import KnowledgeBaseStateOrStr


class AgentsAgentversionsKnowledgebasesRequest(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the knowledge base to associate with the agent."""

    description: str
    """A description of what the agent should use the knowledge base for."""

    knowledge_base_state: Optional[KnowledgeBaseStateOrStr] = Field(default=UNSET, alias="knowledgeBaseState")
    """Specifies whether to use the knowledge base or not when sending an InvokeAgent request."""


class AgentsAgentversionsKnowledgebasesRequestDict(TypedDict):
    knowledge_base_id: str
    description: str
    knowledge_base_state: NotRequired[KnowledgeBaseStateOrStr]
