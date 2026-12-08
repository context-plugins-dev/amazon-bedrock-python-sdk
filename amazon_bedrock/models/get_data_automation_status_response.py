from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_data_automation_runtime_output_configuration import (
    BedrockDataAutomationRuntimeOutputConfiguration,
    BedrockDataAutomationRuntimeOutputConfigurationDict,
)
from .enums.status_created import StatusCreatedOrStr


class GetDataAutomationStatusResponse(SdkBaseModel):
    status: Optional[StatusCreatedOrStr] = UNSET
    """Job Status."""

    error_type: Optional[str] = Field(default=UNSET, alias="errorType")
    """Error Type."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """Error Message."""

    output_configuration: Optional[BedrockDataAutomationRuntimeOutputConfiguration] = Field(
        default=UNSET, alias="outputConfiguration"
    )
    job_submission_time: Optional[str] = Field(default=UNSET, alias="jobSubmissionTime")
    """Job Submission time."""

    job_completion_time: Optional[str] = Field(default=UNSET, alias="jobCompletionTime")
    """Job completion time."""

    job_duration_in_seconds: Optional[int] = Field(default=UNSET, alias="jobDurationInSeconds")
    """Job duration in seconds."""


class GetDataAutomationStatusResponseDict(TypedDict):
    status: NotRequired[StatusCreatedOrStr]
    error_type: NotRequired[str]
    error_message: NotRequired[str]
    output_configuration: NotRequired[BedrockDataAutomationRuntimeOutputConfigurationDict]
    job_submission_time: NotRequired[str]
    job_completion_time: NotRequired[str]
    job_duration_in_seconds: NotRequired[int]
