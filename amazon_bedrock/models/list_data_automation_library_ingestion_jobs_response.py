from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_automation_library_ingestion_job_summary import (
    DataAutomationLibraryIngestionJobSummary,
    DataAutomationLibraryIngestionJobSummaryDict,
)


class ListDataAutomationLibraryIngestionJobsResponse(SdkBaseModel):
    jobs: Optional[list[DataAutomationLibraryIngestionJobSummary]] = UNSET
    """List of data automation library ingestion jobs"""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token for retrieving the next set of results"""


class ListDataAutomationLibraryIngestionJobsResponseDict(TypedDict):
    jobs: NotRequired[list[DataAutomationLibraryIngestionJobSummaryDict]]
    next_token: NotRequired[str]
