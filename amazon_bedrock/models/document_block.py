from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .citations_config import CitationsConfig, CitationsConfigDict
from .document_source import DocumentSource, DocumentSourceDict
from .enums.format_document_block import FormatDocumentBlockOrStr


class DocumentBlock(SdkBaseModel):
    format: Optional[FormatDocumentBlockOrStr] = UNSET
    """The format of a document, or its extension."""

    name: str
    """A name for the document. The name can only contain the following characters: Alphanumeric characters Whitespace
    characters (no more than one in a row) Hyphens Parentheses Square brackets This field is vulnerable to prompt
    injections, because the model might inadvertently interpret it as instructions. Therefore, we recommend that you
    specify a neutral name."""

    source: DocumentSource
    """Exactly one member is set."""

    context: Optional[str] = UNSET
    """Contextual information about how the document should be processed or interpreted by the model when generating
    citations."""

    citations: Optional[CitationsConfig] = UNSET


class DocumentBlockDict(TypedDict):
    format: NotRequired[FormatDocumentBlockOrStr]
    name: str
    source: DocumentSourceDict
    context: NotRequired[str]
    citations: NotRequired[CitationsConfigDict]
