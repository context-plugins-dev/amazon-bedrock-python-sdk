from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retrieval_filter import RetrievalFilter, RetrievalFilterDict


class RetrievalOverrides(SdkBaseModel):
    filter: Optional[RetrievalFilter] = UNSET
    """Exactly one member is set."""

    max_number_of_results: Optional[int] = Field(default=UNSET, alias="maxNumberOfResults")
    """The maximum number of results to return."""


class RetrievalOverridesDict(TypedDict):
    filter: NotRequired[RetrievalFilterDict]
    max_number_of_results: NotRequired[int]
