from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_model_import_jobs_api import StatusAmazonBedrockModelImportJobsApiOrStr
from .model_data_source import ModelDataSource, ModelDataSourceDict
from .vpc_config import VpcConfig, VpcConfigDict


class GetModelImportJobResponse(SdkBaseModel):
    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    """The Amazon Resource Name (ARN) of the import job."""

    job_name: Optional[str] = Field(default=UNSET, alias="jobName")
    """The name of the import job."""

    imported_model_name: Optional[str] = Field(default=UNSET, alias="importedModelName")
    """The name of the imported model."""

    imported_model_arn: Optional[str] = Field(default=UNSET, alias="importedModelArn")
    """The Amazon Resource Name (ARN) of the imported model."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role associated with this job."""

    model_data_source: Optional[ModelDataSource] = Field(default=UNSET, alias="modelDataSource")
    """Exactly one member is set."""

    status: Optional[StatusAmazonBedrockModelImportJobsApiOrStr] = UNSET
    """The status of the job. A successful job transitions from in-progress to completed when the imported model is
    ready to use. If the job failed, the failure message contains information about why the job failed."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """Information about why the import job failed."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The time the resource was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """Time the resource was last modified."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """Time that the resource transitioned to terminal state."""

    vpc_config: Optional[VpcConfig] = Field(default=UNSET, alias="vpcConfig")
    imported_model_kms_key_arn: Optional[str] = Field(default=UNSET, alias="importedModelKmsKeyArn")
    """The imported model is encrypted at rest using this key."""


class GetModelImportJobResponseDict(TypedDict):
    job_arn: NotRequired[str]
    job_name: NotRequired[str]
    imported_model_name: NotRequired[str]
    imported_model_arn: NotRequired[str]
    role_arn: NotRequired[str]
    model_data_source: NotRequired[ModelDataSourceDict]
    status: NotRequired[StatusAmazonBedrockModelImportJobsApiOrStr]
    failure_message: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    vpc_config: NotRequired[VpcConfigDict]
    imported_model_kms_key_arn: NotRequired[str]
