from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .search_criteria import SearchCriteria, SearchCriteriaDict


class MemoriesRetrieveRequest(SdkBaseModel):
    namespace: Optional[str] = UNSET
    """The exact namespace to filter memory records by. Searches for memory records that matches the provided namespace
    value. Either namespace or namespacePath is required."""

    namespace_path: Optional[str] = Field(default=UNSET, alias="namespacePath")
    """Use namespacePath for hierarchical retrievals. Return all memory records where namespace falls under the same
    parent hierarchy. Either namespace or namespacePath is required."""

    search_criteria: SearchCriteria = Field(alias="searchCriteria")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call. The default value is 20."""


class MemoriesRetrieveRequestDict(TypedDict):
    namespace: NotRequired[str]
    namespace_path: NotRequired[str]
    search_criteria: SearchCriteriaDict
    next_token: NotRequired[str]
    max_results: NotRequired[int]
