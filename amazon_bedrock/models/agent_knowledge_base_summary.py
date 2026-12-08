from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.knowledge_base_state_variant_bwpziu import KnowledgeBaseStateVariantBwpziuOrStr


class AgentKnowledgeBaseSummary(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the knowledge base associated with an agent."""

    description: Optional[str] = UNSET
    """The description of the knowledge base associated with an agent."""

    knowledge_base_state: KnowledgeBaseStateVariantBwpziuOrStr = Field(alias="knowledgeBaseState")
    """Specifies whether the agent uses the knowledge base or not when sending an InvokeAgent request."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the knowledge base associated with an agent was last updated."""


class AgentKnowledgeBaseSummaryDict(TypedDict):
    knowledge_base_id: str
    description: NotRequired[str]
    knowledge_base_state: KnowledgeBaseStateVariantBwpziuOrStr
    updated_at: RFC3339DateTime
