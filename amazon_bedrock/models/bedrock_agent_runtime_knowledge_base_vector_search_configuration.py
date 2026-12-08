from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_implicit_filter_configuration import (
    BedrockAgentRuntimeImplicitFilterConfiguration,
    BedrockAgentRuntimeImplicitFilterConfigurationDict,
)
from .bedrock_agent_runtime_vector_search_reranking_configuration import (
    BedrockAgentRuntimeVectorSearchRerankingConfiguration,
    BedrockAgentRuntimeVectorSearchRerankingConfigurationDict,
)
from .enums.override_search_type import OverrideSearchTypeOrStr
from .retrieval_filter import RetrievalFilter, RetrievalFilterDict


class BedrockAgentRuntimeKnowledgeBaseVectorSearchConfiguration(SdkBaseModel):
    number_of_results: Optional[int] = Field(default=UNSET, alias="numberOfResults")
    """The number of source chunks to retrieve."""

    override_search_type: Optional[OverrideSearchTypeOrStr] = Field(default=UNSET, alias="overrideSearchType")
    """By default, Amazon Bedrock decides a search strategy for you. If you're using an Amazon OpenSearch Serverless
    vector store that contains a filterable text field, you can specify whether to query the knowledge base with a
    HYBRID search using both vector embeddings and raw text, or SEMANTIC search using only vector embeddings. For other
    vector store configurations, only SEMANTIC search is available. For more information, see Test a knowledge base."""

    filter: Optional[RetrievalFilter] = UNSET
    """Exactly one member is set."""

    reranking_configuration: Optional[BedrockAgentRuntimeVectorSearchRerankingConfiguration] = Field(
        default=UNSET, alias="rerankingConfiguration"
    )
    implicit_filter_configuration: Optional[BedrockAgentRuntimeImplicitFilterConfiguration] = Field(
        default=UNSET, alias="implicitFilterConfiguration"
    )


class BedrockAgentRuntimeKnowledgeBaseVectorSearchConfigurationDict(TypedDict):
    number_of_results: NotRequired[int]
    override_search_type: NotRequired[OverrideSearchTypeOrStr]
    filter: NotRequired[RetrievalFilterDict]
    reranking_configuration: NotRequired[BedrockAgentRuntimeVectorSearchRerankingConfigurationDict]
    implicit_filter_configuration: NotRequired[BedrockAgentRuntimeImplicitFilterConfigurationDict]
