from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retrieval_instruction_content import RetrievalInstructionContent, RetrievalInstructionContentDict


class RetrievalinstructionsRequestUpdateRetrievalInstruction(SdkBaseModel):
    instruction: RetrievalInstructionContent
    description: Optional[str] = UNSET
    """A replacement description; applied together with the content when the review passes. Omit to clear."""


class RetrievalinstructionsRequestUpdateRetrievalInstructionDict(TypedDict):
    instruction: RetrievalInstructionContentDict
    description: NotRequired[str]
