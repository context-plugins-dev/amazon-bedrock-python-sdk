from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retrieval_instruction_summary import RetrievalInstructionSummary, RetrievalInstructionSummaryDict


class ListRetrievalInstructionsResponse(SdkBaseModel):
    retrieval_instruction_summaries: list[RetrievalInstructionSummary] = Field(alias="retrievalInstructionSummaries")
    """The retrieval instruction summaries in this page."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to pass to the next ListRetrievalInstructions call, absent on the last page."""


class ListRetrievalInstructionsResponseDict(TypedDict):
    retrieval_instruction_summaries: list[RetrievalInstructionSummaryDict]
    next_token: NotRequired[str]
