from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_agent_runtime_knowledge_base_retrieval_configuration import (
    BedrockAgentRuntimeKnowledgeBaseRetrievalConfiguration,
    BedrockAgentRuntimeKnowledgeBaseRetrievalConfigurationDict,
)


class BedrockAgentRuntimeKnowledgeBaseConfiguration(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier for a knowledge base attached to the agent."""

    retrieval_configuration: BedrockAgentRuntimeKnowledgeBaseRetrievalConfiguration = Field(
        alias="retrievalConfiguration"
    )


class BedrockAgentRuntimeKnowledgeBaseConfigurationDict(TypedDict):
    knowledge_base_id: str
    retrieval_configuration: BedrockAgentRuntimeKnowledgeBaseRetrievalConfigurationDict
