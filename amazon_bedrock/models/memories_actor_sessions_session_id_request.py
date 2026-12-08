from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_input import FilterInput, FilterInputDict


class MemoriesActorSessionsSessionIdRequest(SdkBaseModel):
    include_payloads: Optional[bool] = Field(default=UNSET, alias="includePayloads")
    """Specifies whether to include event payloads in the response. Set to true to include payloads, or false to exclude
    them."""

    filter: Optional[FilterInput] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call. The default value is 20."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""


class MemoriesActorSessionsSessionIdRequestDict(TypedDict):
    include_payloads: NotRequired[bool]
    filter: NotRequired[FilterInputDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
