from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_annotated_chunk import (
    AutomatedReasoningPolicyAnnotatedChunk,
    AutomatedReasoningPolicyAnnotatedChunkDict,
)
from .automated_reasoning_policy_atomic_statement import (
    AutomatedReasoningPolicyAtomicStatement,
    AutomatedReasoningPolicyAtomicStatementDict,
)


class AutomatedReasoningPolicyReportSourceDocument(SdkBaseModel):
    document_name: str = Field(alias="documentName")
    """The name of the source document that was analyzed."""

    document_hash: str = Field(alias="documentHash")
    """A SHA-256 hash of the document content, used for verification and ensuring the document hasn't changed since
    analysis."""

    document_id: str = Field(alias="documentId")
    """A unique identifier for this document within the fidelity report."""

    atomic_statements: list[AutomatedReasoningPolicyAtomicStatement] = Field(alias="atomicStatements")
    """The list of atomic statements extracted from this document, representing the fundamental units of meaning used
    for grounding."""

    document_content: list[AutomatedReasoningPolicyAnnotatedChunk] = Field(alias="documentContent")
    """The document's content organized into annotated chunks with line number information for precise referencing."""


class AutomatedReasoningPolicyReportSourceDocumentDict(TypedDict):
    document_name: str
    document_hash: str
    document_id: str
    atomic_statements: list[AutomatedReasoningPolicyAtomicStatementDict]
    document_content: list[AutomatedReasoningPolicyAnnotatedChunkDict]
