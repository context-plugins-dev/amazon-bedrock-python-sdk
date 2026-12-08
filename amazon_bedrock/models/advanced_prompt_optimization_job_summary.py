from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.job_status import JobStatusOrStr


class AdvancedPromptOptimizationJobSummary(SdkBaseModel):
    job_arn: str = Field(alias="jobArn")
    """The Amazon Resource Name (ARN) of the job."""

    job_name: str = Field(alias="jobName")
    """The name of the job."""

    job_status: JobStatusOrStr = Field(alias="jobStatus")
    """The status of the job."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time at which the job was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """The time at which the job was last modified."""


class AdvancedPromptOptimizationJobSummaryDict(TypedDict):
    job_arn: str
    job_name: str
    job_status: JobStatusOrStr
    creation_time: RFC3339DateTime
    last_modified_time: NotRequired[RFC3339DateTime]
