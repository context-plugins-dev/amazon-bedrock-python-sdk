from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_precomputed_rag_source_config import (
    EvaluationPrecomputedRagSourceConfig,
    EvaluationPrecomputedRagSourceConfigDict,
)
from .knowledge_base_config import KnowledgeBaseConfig, KnowledgeBaseConfigDict


class RagConfig(SdkBaseModel):
    """Exactly one member is set."""

    knowledge_base_config: Optional[KnowledgeBaseConfig] = Field(default=UNSET, alias="knowledgeBaseConfig")
    """Exactly one member is set."""

    precomputed_rag_source_config: Optional[EvaluationPrecomputedRagSourceConfig] = Field(
        default=UNSET, alias="precomputedRagSourceConfig"
    )
    """Exactly one member is set."""


class RagConfigDict(TypedDict):
    knowledge_base_config: NotRequired[KnowledgeBaseConfigDict]
    precomputed_rag_source_config: NotRequired[EvaluationPrecomputedRagSourceConfigDict]
