from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EvaluationPrecomputedRetrieveAndGenerateSourceConfig(SdkBaseModel):
    rag_source_identifier: str = Field(alias="ragSourceIdentifier")
    """A label that identifies the RAG source used for a retrieve-and-generate Knowledge Base evaluation job where you
    provide your own inference response data."""


class EvaluationPrecomputedRetrieveAndGenerateSourceConfigDict(TypedDict):
    rag_source_identifier: str
