from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_annotated_content import (
    AutomatedReasoningPolicyAnnotatedContent,
    AutomatedReasoningPolicyAnnotatedContentDict,
)


class AutomatedReasoningPolicyAnnotatedChunk(SdkBaseModel):
    page_number: Optional[int] = Field(default=UNSET, alias="pageNumber")
    """The page number where this chunk begins, if the document is divided into pages."""

    content: list[AutomatedReasoningPolicyAnnotatedContent]
    """The lines of text contained within this chunk, each annotated with its line number."""


class AutomatedReasoningPolicyAnnotatedChunkDict(TypedDict):
    page_number: NotRequired[int]
    content: list[AutomatedReasoningPolicyAnnotatedContentDict]
