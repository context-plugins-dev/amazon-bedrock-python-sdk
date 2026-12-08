from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_knowledge_base_retrieval_configuration import (
    BedrockAgentRuntimeKnowledgeBaseRetrievalConfiguration,
    BedrockAgentRuntimeKnowledgeBaseRetrievalConfigurationDict,
)


class BedrockAgentRuntimeKnowledgeBase(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier for a knowledge base associated with the inline agent."""

    description: str
    """The description of the knowledge base associated with the inline agent."""

    retrieval_configuration: Optional[BedrockAgentRuntimeKnowledgeBaseRetrievalConfiguration] = Field(
        default=UNSET, alias="retrievalConfiguration"
    )


class BedrockAgentRuntimeKnowledgeBaseDict(TypedDict):
    knowledge_base_id: str
    description: str
    retrieval_configuration: NotRequired[BedrockAgentRuntimeKnowledgeBaseRetrievalConfigurationDict]
