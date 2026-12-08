from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_char_location import DocumentCharLocation, DocumentCharLocationDict
from .document_chunk_location import DocumentChunkLocation, DocumentChunkLocationDict
from .document_page_location import DocumentPageLocation, DocumentPageLocationDict
from .search_result_location import SearchResultLocation, SearchResultLocationDict
from .web_location import WebLocation, WebLocationDict


class CitationLocation(SdkBaseModel):
    """Exactly one member is set."""

    web: Optional[WebLocation] = UNSET
    document_char: Optional[DocumentCharLocation] = Field(default=UNSET, alias="documentChar")
    document_page: Optional[DocumentPageLocation] = Field(default=UNSET, alias="documentPage")
    document_chunk: Optional[DocumentChunkLocation] = Field(default=UNSET, alias="documentChunk")
    search_result_location: Optional[SearchResultLocation] = Field(default=UNSET, alias="searchResultLocation")


class CitationLocationDict(TypedDict):
    web: NotRequired[WebLocationDict]
    document_char: NotRequired[DocumentCharLocationDict]
    document_page: NotRequired[DocumentPageLocationDict]
    document_chunk: NotRequired[DocumentChunkLocationDict]
    search_result_location: NotRequired[SearchResultLocationDict]
