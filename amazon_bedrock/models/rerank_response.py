from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rerank_result import RerankResult, RerankResultDict


class RerankResponse(SdkBaseModel):
    results: list[RerankResult]
    """An array of objects, each of which contains information about the results of reranking."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than can fit in the response, use this token in the nextToken field
    when making another request to return the next batch of results."""


class RerankResponseDict(TypedDict):
    results: list[RerankResultDict]
    next_token: NotRequired[str]
