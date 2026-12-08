from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobs(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token for retrieving the next set of results"""


class DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobsDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
