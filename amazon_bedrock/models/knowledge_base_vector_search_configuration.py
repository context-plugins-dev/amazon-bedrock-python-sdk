from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.override_search_type_amazon_bedrock_evaluation_jobs_api import (
    OverrideSearchTypeAmazonBedrockEvaluationJobsApiOrStr,
)
from .implicit_filter_configuration import ImplicitFilterConfiguration, ImplicitFilterConfigurationDict
from .retrieval_filter import RetrievalFilter, RetrievalFilterDict
from .vector_search_reranking_configuration import (
    VectorSearchRerankingConfiguration,
    VectorSearchRerankingConfigurationDict,
)


class KnowledgeBaseVectorSearchConfiguration(SdkBaseModel):
    number_of_results: Optional[int] = Field(default=UNSET, alias="numberOfResults")
    """The number of text chunks to retrieve; the number of results to return."""

    override_search_type: Optional[OverrideSearchTypeAmazonBedrockEvaluationJobsApiOrStr] = Field(
        default=UNSET, alias="overrideSearchType"
    )
    """By default, Amazon Bedrock decides a search strategy for you. If you're using an Amazon OpenSearch Serverless
    vector store that contains a filterable text field, you can specify whether to query the knowledge base with a
    HYBRID search using both vector embeddings and raw text, or SEMANTIC search using only vector embeddings. For other
    vector store configurations, only SEMANTIC search is available."""

    filter: Optional[RetrievalFilter] = UNSET
    """Exactly one member is set."""

    implicit_filter_configuration: Optional[ImplicitFilterConfiguration] = Field(
        default=UNSET, alias="implicitFilterConfiguration"
    )
    reranking_configuration: Optional[VectorSearchRerankingConfiguration] = Field(
        default=UNSET, alias="rerankingConfiguration"
    )


class KnowledgeBaseVectorSearchConfigurationDict(TypedDict):
    number_of_results: NotRequired[int]
    override_search_type: NotRequired[OverrideSearchTypeAmazonBedrockEvaluationJobsApiOrStr]
    filter: NotRequired[RetrievalFilterDict]
    implicit_filter_configuration: NotRequired[ImplicitFilterConfigurationDict]
    reranking_configuration: NotRequired[VectorSearchRerankingConfigurationDict]
