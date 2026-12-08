from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .extraction_job_filter_input import ExtractionJobFilterInput, ExtractionJobFilterInputDict


class MemoriesExtractionJobsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call. The default value is 20."""

    filter: Optional[ExtractionJobFilterInput] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""


class MemoriesExtractionJobsRequestDict(TypedDict):
    max_results: NotRequired[int]
    filter: NotRequired[ExtractionJobFilterInputDict]
    next_token: NotRequired[str]
