from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_knowledge_base_vector_search_configuration import (
    BedrockAgentRuntimeKnowledgeBaseVectorSearchConfiguration,
    BedrockAgentRuntimeKnowledgeBaseVectorSearchConfigurationDict,
)
from .managed_search_configuration import ManagedSearchConfiguration, ManagedSearchConfigurationDict


class BedrockAgentRuntimeKnowledgeBaseRetrievalConfiguration(SdkBaseModel):
    vector_search_configuration: Optional[BedrockAgentRuntimeKnowledgeBaseVectorSearchConfiguration] = Field(
        default=UNSET, alias="vectorSearchConfiguration"
    )
    managed_search_configuration: Optional[ManagedSearchConfiguration] = Field(
        default=UNSET, alias="managedSearchConfiguration"
    )


class BedrockAgentRuntimeKnowledgeBaseRetrievalConfigurationDict(TypedDict):
    vector_search_configuration: NotRequired[BedrockAgentRuntimeKnowledgeBaseVectorSearchConfigurationDict]
    managed_search_configuration: NotRequired[ManagedSearchConfigurationDict]
