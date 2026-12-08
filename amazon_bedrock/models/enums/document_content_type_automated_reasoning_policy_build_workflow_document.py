from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DocumentContentTypeAutomatedReasoningPolicyBuildWorkflowDocument(str, Enum):
    """The MIME type of the document content (e.g., text/plain, application/pdf, text/markdown)."""

    PDF = "pdf"
    TXT = "txt"

    __str__ = str.__str__


DocumentContentTypeAutomatedReasoningPolicyBuildWorkflowDocumentOrStr: TypeAlias = Annotated[
    DocumentContentTypeAutomatedReasoningPolicyBuildWorkflowDocument | str,
    open_enum_validator(DocumentContentTypeAutomatedReasoningPolicyBuildWorkflowDocument),
]
