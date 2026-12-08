from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retrieval_instruction_version_summary import (
    RetrievalInstructionVersionSummary,
    RetrievalInstructionVersionSummaryDict,
)


class ListRetrievalInstructionVersionsResponse(SdkBaseModel):
    retrieval_instruction_version_summaries: list[RetrievalInstructionVersionSummary] = Field(
        alias="retrievalInstructionVersionSummaries"
    )
    """The version summaries in this page, newest first."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to pass to the next ListRetrievalInstructionVersions call, absent on the last page."""


class ListRetrievalInstructionVersionsResponseDict(TypedDict):
    retrieval_instruction_version_summaries: list[RetrievalInstructionVersionSummaryDict]
    next_token: NotRequired[str]
