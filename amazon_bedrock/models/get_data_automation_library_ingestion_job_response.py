from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_automation_library_ingestion_job import (
    DataAutomationLibraryIngestionJob,
    DataAutomationLibraryIngestionJobDict,
)


class GetDataAutomationLibraryIngestionJobResponse(SdkBaseModel):
    job: Optional[DataAutomationLibraryIngestionJob] = UNSET


class GetDataAutomationLibraryIngestionJobResponseDict(TypedDict):
    job: NotRequired[DataAutomationLibraryIngestionJobDict]
