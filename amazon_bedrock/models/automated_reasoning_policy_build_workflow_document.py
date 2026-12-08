from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.document_content_type_automated_reasoning_policy_build_workflow_document import (
    DocumentContentTypeAutomatedReasoningPolicyBuildWorkflowDocumentOrStr,
)


class AutomatedReasoningPolicyBuildWorkflowDocument(SdkBaseModel):
    document: str
    """The actual content of the source document that will be analyzed to extract policy rules and concepts."""

    document_content_type: DocumentContentTypeAutomatedReasoningPolicyBuildWorkflowDocumentOrStr = Field(
        alias="documentContentType"
    )
    """The MIME type of the document content (e.g., text/plain, application/pdf, text/markdown)."""

    document_name: str = Field(alias="documentName")
    """A descriptive name for the document that helps identify its purpose and content."""

    document_description: Optional[str] = Field(default=UNSET, alias="documentDescription")
    """A detailed description of the document's content and how it should be used in the policy generation process."""


class AutomatedReasoningPolicyBuildWorkflowDocumentDict(TypedDict):
    document: str
    document_content_type: DocumentContentTypeAutomatedReasoningPolicyBuildWorkflowDocumentOrStr
    document_name: str
    document_description: NotRequired[str]
