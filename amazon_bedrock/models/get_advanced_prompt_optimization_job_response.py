from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .advanced_prompt_optimization_input_config import (
    AdvancedPromptOptimizationInputConfig,
    AdvancedPromptOptimizationInputConfigDict,
)
from .advanced_prompt_optimization_output_config import (
    AdvancedPromptOptimizationOutputConfig,
    AdvancedPromptOptimizationOutputConfigDict,
)
from .enums.job_status_get_advanced_prompt_optimization_job_response import (
    JobStatusGetAdvancedPromptOptimizationJobResponseOrStr,
)
from .model_configuration import ModelConfiguration, ModelConfigurationDict


class GetAdvancedPromptOptimizationJobResponse(SdkBaseModel):
    job_arn: str = Field(alias="jobArn")
    """The Amazon Resource Name (ARN) of the advanced prompt optimization job."""

    job_name: str = Field(alias="jobName")
    """The name of the advanced prompt optimization job."""

    job_description: Optional[str] = Field(default=UNSET, alias="jobDescription")
    """The description of the advanced prompt optimization job."""

    job_status: JobStatusGetAdvancedPromptOptimizationJobResponseOrStr = Field(alias="jobStatus")
    """The status of the advanced prompt optimization job."""

    input_config: AdvancedPromptOptimizationInputConfig = Field(alias="inputConfig")
    output_config: AdvancedPromptOptimizationOutputConfig = Field(alias="outputConfig")
    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the output data."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time at which the advanced prompt optimization job was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """The time at which the advanced prompt optimization job was last modified."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """If the job failed, a message describing the reason for the failure."""

    model_configurations: list[ModelConfiguration] = Field(alias="modelConfigurations")
    """The model configurations used in the optimization job."""


class GetAdvancedPromptOptimizationJobResponseDict(TypedDict):
    job_arn: str
    job_name: str
    job_description: NotRequired[str]
    job_status: JobStatusGetAdvancedPromptOptimizationJobResponseOrStr
    input_config: AdvancedPromptOptimizationInputConfigDict
    output_config: AdvancedPromptOptimizationOutputConfigDict
    encryption_key_arn: NotRequired[str]
    creation_time: RFC3339DateTime
    last_modified_time: NotRequired[RFC3339DateTime]
    failure_message: NotRequired[str]
    model_configurations: list[ModelConfigurationDict]
