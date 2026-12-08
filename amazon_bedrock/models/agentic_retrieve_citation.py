from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agentic_retrieve_citation_reference import AgenticRetrieveCitationReference, AgenticRetrieveCitationReferenceDict


class AgenticRetrieveCitation(SdkBaseModel):
    start_index: int = Field(alias="startIndex")
    """Character offset start in the answer text."""

    end_index: int = Field(alias="endIndex")
    """Character offset end (exclusive) in the answer text."""

    references: list[AgenticRetrieveCitationReference]
    """References to results that support this span."""


class AgenticRetrieveCitationDict(TypedDict):
    start_index: int
    end_index: int
    references: list[AgenticRetrieveCitationReferenceDict]
