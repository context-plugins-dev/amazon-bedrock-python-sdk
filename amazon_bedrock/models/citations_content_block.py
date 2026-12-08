from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .citation import Citation, CitationDict
from .citation_generated_content import CitationGeneratedContent, CitationGeneratedContentDict


class CitationsContentBlock(SdkBaseModel):
    content: Optional[list[CitationGeneratedContent]] = UNSET
    """The generated content that is supported by the associated citations."""

    citations: Optional[list[Citation]] = UNSET
    """An array of citations that reference the source documents used to generate the associated content."""


class CitationsContentBlockDict(TypedDict):
    content: NotRequired[list[CitationGeneratedContentDict]]
    citations: NotRequired[list[CitationDict]]
