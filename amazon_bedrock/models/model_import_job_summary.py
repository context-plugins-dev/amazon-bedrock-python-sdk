from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_model_import_job_summary import StatusModelImportJobSummaryOrStr


class ModelImportJobSummary(SdkBaseModel):
    job_arn: str = Field(alias="jobArn")
    """The Amazon Resource Name (ARN) of the import job."""

    job_name: str = Field(alias="jobName")
    """The name of the import job."""

    status: StatusModelImportJobSummaryOrStr
    """The status of the imported job."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """The time when the import job was last modified."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time import job was created."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The time when import job ended."""

    imported_model_arn: Optional[str] = Field(default=UNSET, alias="importedModelArn")
    """The Amazon resource Name (ARN) of the imported model."""

    imported_model_name: Optional[str] = Field(default=UNSET, alias="importedModelName")
    """The name of the imported model."""


class ModelImportJobSummaryDict(TypedDict):
    job_arn: str
    job_name: str
    status: StatusModelImportJobSummaryOrStr
    last_modified_time: NotRequired[RFC3339DateTime]
    creation_time: RFC3339DateTime
    end_time: NotRequired[RFC3339DateTime]
    imported_model_arn: NotRequired[str]
    imported_model_name: NotRequired[str]
