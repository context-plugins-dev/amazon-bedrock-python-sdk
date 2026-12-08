from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.knowledge_base_state_variant_bwpziu import KnowledgeBaseStateVariantBwpziuOrStr


class AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    """Specifies a new description for the knowledge base associated with an agent."""

    knowledge_base_state: Optional[KnowledgeBaseStateVariantBwpziuOrStr] = Field(
        default=UNSET, alias="knowledgeBaseState"
    )
    """Specifies whether the agent uses the knowledge base or not when sending an InvokeAgent request."""


class AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequestDict(TypedDict):
    description: NotRequired[str]
    knowledge_base_state: NotRequired[KnowledgeBaseStateVariantBwpziuOrStr]
