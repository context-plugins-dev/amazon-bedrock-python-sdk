from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.model_invocation_type import ModelInvocationTypeOrStr
from .enums.status_submitted import StatusSubmittedOrStr
from .model_invocation_job_input_data_config import (
    ModelInvocationJobInputDataConfig,
    ModelInvocationJobInputDataConfigDict,
)
from .model_invocation_job_output_data_config import (
    ModelInvocationJobOutputDataConfig,
    ModelInvocationJobOutputDataConfigDict,
)
from .vpc_config import VpcConfig, VpcConfigDict


class GetModelInvocationJobResponse(SdkBaseModel):
    job_arn: str = Field(alias="jobArn")
    """The Amazon Resource Name (ARN) of the batch inference job."""

    job_name: Optional[str] = Field(default=UNSET, alias="jobName")
    """The name of the batch inference job."""

    model_id: str = Field(alias="modelId")
    """The unique identifier of the foundation model used for model inference."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the service role with permissions to carry out and manage batch inference. You
    can use the console to create a default service role or follow the steps at Create a service role for batch
    inference."""

    status: Optional[StatusSubmittedOrStr] = UNSET
    """The status of the batch inference job. The following statuses are possible: Submitted – This job has been
    submitted to a queue for validation. Validating – This job is being validated for the requirements described in
    Format and upload your batch inference data. The criteria include the following: Your IAM service role has access to
    the Amazon S3 buckets containing your files. Your files are .jsonl files and each individual record is a JSON object
    in the correct format. Note that validation doesn't check if the modelInput value matches the request body for the
    model. Your files fulfill the req"""

    message: Optional[str] = UNSET
    """If the batch inference job failed, this field contains a message describing why the job failed."""

    submit_time: RFC3339DateTime = Field(alias="submitTime")
    """The time at which the batch inference job was submitted."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """The time at which the batch inference job was last modified."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The time at which the batch inference job ended."""

    input_data_config: ModelInvocationJobInputDataConfig = Field(alias="inputDataConfig")
    """Exactly one member is set."""

    output_data_config: ModelInvocationJobOutputDataConfig = Field(alias="outputDataConfig")
    """Exactly one member is set."""

    vpc_config: Optional[VpcConfig] = Field(default=UNSET, alias="vpcConfig")
    timeout_duration_in_hours: Optional[int] = Field(default=UNSET, alias="timeoutDurationInHours")
    """The number of hours after which batch inference job was set to time out."""

    job_expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="jobExpirationTime")
    """The time at which the batch inference job times or timed out."""

    model_invocation_type: Optional[ModelInvocationTypeOrStr] = Field(default=UNSET, alias="modelInvocationType")
    """The invocation endpoint for ModelInvocationJob"""

    total_record_count: Optional[int] = Field(default=UNSET, alias="totalRecordCount")
    """The total number of records in the batch inference job."""

    processed_record_count: Optional[int] = Field(default=UNSET, alias="processedRecordCount")
    """The number of records that have been processed in the batch inference job."""

    success_record_count: Optional[int] = Field(default=UNSET, alias="successRecordCount")
    """The number of records that were successfully processed in the batch inference job."""

    error_record_count: Optional[int] = Field(default=UNSET, alias="errorRecordCount")
    """The number of records that failed to process in the batch inference job."""


class GetModelInvocationJobResponseDict(TypedDict):
    job_arn: str
    job_name: NotRequired[str]
    model_id: str
    client_request_token: NotRequired[str]
    role_arn: str
    status: NotRequired[StatusSubmittedOrStr]
    message: NotRequired[str]
    submit_time: RFC3339DateTime
    last_modified_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    input_data_config: ModelInvocationJobInputDataConfigDict
    output_data_config: ModelInvocationJobOutputDataConfigDict
    vpc_config: NotRequired[VpcConfigDict]
    timeout_duration_in_hours: NotRequired[int]
    job_expiration_time: NotRequired[RFC3339DateTime]
    model_invocation_type: NotRequired[ModelInvocationTypeOrStr]
    total_record_count: NotRequired[int]
    processed_record_count: NotRequired[int]
    success_record_count: NotRequired[int]
    error_record_count: NotRequired[int]
