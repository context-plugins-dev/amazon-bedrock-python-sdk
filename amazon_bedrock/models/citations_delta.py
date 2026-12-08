from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .citation_location import CitationLocation, CitationLocationDict
from .citation_source_content_delta import CitationSourceContentDelta, CitationSourceContentDeltaDict


class CitationsDelta(SdkBaseModel):
    title: Optional[str] = UNSET
    """The title or identifier of the source document being cited."""

    source: Optional[str] = UNSET
    """The source from the original search result that provided the cited content."""

    source_content: Optional[list[CitationSourceContentDelta]] = Field(default=UNSET, alias="sourceContent")
    """The specific content from the source document that was referenced or cited in the generated response."""

    location: Optional[CitationLocation] = UNSET
    """Exactly one member is set."""


class CitationsDeltaDict(TypedDict):
    title: NotRequired[str]
    source: NotRequired[str]
    source_content: NotRequired[list[CitationSourceContentDeltaDict]]
    location: NotRequired[CitationLocationDict]
