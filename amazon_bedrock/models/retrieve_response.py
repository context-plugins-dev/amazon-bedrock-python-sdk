from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.guardrail_action import GuardrailActionOrStr
from .knowledge_base_retrieval_result import KnowledgeBaseRetrievalResult, KnowledgeBaseRetrievalResultDict


class RetrieveResponse(SdkBaseModel):
    retrieval_results: list[KnowledgeBaseRetrievalResult] = Field(alias="retrievalResults")
    """A list of results from querying the knowledge base."""

    guardrail_action: Optional[GuardrailActionOrStr] = Field(default=UNSET, alias="guardrailAction")
    """Specifies if there is a guardrail intervention in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more results than can fit in the response, the response returns a nextToken. Use this token in the
    nextToken field of another request to retrieve the next batch of results."""


class RetrieveResponseDict(TypedDict):
    retrieval_results: list[KnowledgeBaseRetrievalResultDict]
    guardrail_action: NotRequired[GuardrailActionOrStr]
    next_token: NotRequired[str]
