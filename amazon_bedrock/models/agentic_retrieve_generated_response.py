from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_citation import AgenticRetrieveCitation, AgenticRetrieveCitationDict


class AgenticRetrieveGeneratedResponse(SdkBaseModel):
    answer: str
    """The generated answer text."""

    citations: Optional[list[AgenticRetrieveCitation]] = UNSET
    """Citations mapping spans of the answer to supporting results."""


class AgenticRetrieveGeneratedResponseDict(TypedDict):
    answer: str
    citations: NotRequired[list[AgenticRetrieveCitationDict]]
