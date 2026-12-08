from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EvaluationPrecomputedRetrieveSourceConfig(SdkBaseModel):
    rag_source_identifier: str = Field(alias="ragSourceIdentifier")
    """A label that identifies the RAG source used for a retrieve-only Knowledge Base evaluation job where you provide
    your own inference response data."""


class EvaluationPrecomputedRetrieveSourceConfigDict(TypedDict):
    rag_source_identifier: str
