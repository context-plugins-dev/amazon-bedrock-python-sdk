from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.job_status_data_automation_library_ingestion_job_summary import (
    JobStatusDataAutomationLibraryIngestionJobSummaryOrStr,
)
from .enums.operation_type_data_automation_library_ingestion_job_summary import (
    OperationTypeDataAutomationLibraryIngestionJobSummaryOrStr,
)


class DataAutomationLibraryIngestionJobSummary(SdkBaseModel):
    job_arn: str = Field(alias="jobArn")
    job_status: JobStatusDataAutomationLibraryIngestionJobSummaryOrStr = Field(alias="jobStatus")
    entity_type: Literal["VOCABULARY"] = Field(default="VOCABULARY", alias="entityType")
    operation_type: OperationTypeDataAutomationLibraryIngestionJobSummaryOrStr = Field(alias="operationType")
    creation_time: RFC3339DateTime = Field(alias="creationTime")
    completion_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completionTime")


class DataAutomationLibraryIngestionJobSummaryDict(TypedDict):
    job_arn: str
    job_status: JobStatusDataAutomationLibraryIngestionJobSummaryOrStr
    entity_type: Literal["VOCABULARY"]
    operation_type: OperationTypeDataAutomationLibraryIngestionJobSummaryOrStr
    creation_time: RFC3339DateTime
    completion_time: NotRequired[RFC3339DateTime]
