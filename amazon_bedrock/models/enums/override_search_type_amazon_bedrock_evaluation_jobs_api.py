from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OverrideSearchTypeAmazonBedrockEvaluationJobsApi(str, Enum):
    """By default, Amazon Bedrock decides a search strategy for you. If you're using an Amazon OpenSearch Serverless
    vector store that contains a filterable text field, you can specify whether to query the knowledge base with a
    HYBRID search using both vector embeddings and raw text, or SEMANTIC search using only vector embeddings. For other
    vector store configurations, only SEMANTIC search is available."""

    HYBRID = "HYBRID"
    SEMANTIC = "SEMANTIC"

    __str__ = str.__str__


OverrideSearchTypeAmazonBedrockEvaluationJobsApiOrStr: TypeAlias = Annotated[
    OverrideSearchTypeAmazonBedrockEvaluationJobsApi | str,
    open_enum_validator(OverrideSearchTypeAmazonBedrockEvaluationJobsApi),
]
