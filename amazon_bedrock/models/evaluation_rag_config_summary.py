from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluationRagConfigSummary(SdkBaseModel):
    bedrock_knowledge_base_identifiers: Optional[list[str]] = Field(
        default=UNSET, alias="bedrockKnowledgeBaseIdentifiers"
    )
    """The Amazon Resource Names (ARNs) of the Knowledge Base resources used for a Knowledge Base evaluation job where
    Amazon Bedrock invokes the Knowledge Base for you."""

    precomputed_rag_source_identifiers: Optional[list[str]] = Field(
        default=UNSET, alias="precomputedRagSourceIdentifiers"
    )
    """A label that identifies the RAG sources used for a Knowledge Base evaluation job where you provide your own
    inference response data."""


class EvaluationRagConfigSummaryDict(TypedDict):
    bedrock_knowledge_base_identifiers: NotRequired[list[str]]
    precomputed_rag_source_identifiers: NotRequired[list[str]]
