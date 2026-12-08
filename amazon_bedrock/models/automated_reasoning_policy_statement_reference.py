from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyStatementReference(SdkBaseModel):
    document_id: str = Field(alias="documentId")
    """The unique identifier of the document containing the referenced statement."""

    statement_id: str = Field(alias="statementId")
    """The unique identifier of the specific atomic statement being referenced."""


class AutomatedReasoningPolicyStatementReferenceDict(TypedDict):
    document_id: str
    statement_id: str
