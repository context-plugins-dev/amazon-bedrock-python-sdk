from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetrievalInstructionContent(SdkBaseModel):
    retrieval_guidance: Optional[str] = Field(default=UNSET, alias="retrievalGuidance")
    """How to interpret and decompose the question, and what to prioritise when searching."""

    persona: Optional[str] = UNSET
    """Who the assistant is: identity, tone and language."""

    answer_format: Optional[str] = Field(default=UNSET, alias="answerFormat")
    """How the answer is structured, including how sources are cited."""

    answer_policy: Optional[str] = Field(default=UNSET, alias="answerPolicy")
    """Whether and how to answer: how strongly an answer must be supported, and what to do with questions outside
    scope."""


class RetrievalInstructionContentDict(TypedDict):
    retrieval_guidance: NotRequired[str]
    persona: NotRequired[str]
    answer_format: NotRequired[str]
    answer_policy: NotRequired[str]
