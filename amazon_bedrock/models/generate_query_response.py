from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .generated_query import GeneratedQuery, GeneratedQueryDict


class GenerateQueryResponse(SdkBaseModel):
    queries: Optional[list[GeneratedQuery]] = UNSET
    """A list of objects, each of which defines a generated query that can correspond to the natural language
    queries."""


class GenerateQueryResponseDict(TypedDict):
    queries: NotRequired[list[GeneratedQueryDict]]
