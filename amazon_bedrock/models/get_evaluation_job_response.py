from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.application_type import ApplicationTypeOrStr
from .enums.job_type import JobTypeOrStr
from .enums.status_amazon_bedrock_evaluation_jobs_api import StatusAmazonBedrockEvaluationJobsApiOrStr
from .evaluation_config import EvaluationConfig, EvaluationConfigDict
from .evaluation_inference_config import EvaluationInferenceConfig, EvaluationInferenceConfigDict
from .evaluation_output_data_config import EvaluationOutputDataConfig, EvaluationOutputDataConfigDict


class GetEvaluationJobResponse(SdkBaseModel):
    job_name: str = Field(alias="jobName")
    """The name for the evaluation job."""

    status: StatusAmazonBedrockEvaluationJobsApiOrStr
    """The current status of the evaluation job."""

    job_arn: str = Field(alias="jobArn")
    """The Amazon Resource Name (ARN) of the evaluation job."""

    job_description: Optional[str] = Field(default=UNSET, alias="jobDescription")
    """The description of the evaluation job."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM service role used in the evaluation job."""

    customer_encryption_key_id: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyId")
    """The Amazon Resource Name (ARN) of the customer managed encryption key specified when the evaluation job was
    created."""

    job_type: JobTypeOrStr = Field(alias="jobType")
    """Specifies whether the evaluation job is automated or human-based."""

    application_type: Optional[ApplicationTypeOrStr] = Field(default=UNSET, alias="applicationType")
    """Specifies whether the evaluation job is for evaluating a model or evaluating a knowledge base (retrieval and
    response generation)."""

    evaluation_config: EvaluationConfig = Field(alias="evaluationConfig")
    """Exactly one member is set."""

    inference_config: EvaluationInferenceConfig = Field(alias="inferenceConfig")
    """Exactly one member is set."""

    output_data_config: EvaluationOutputDataConfig = Field(alias="outputDataConfig")
    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time the evaluation job was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """The time the evaluation job was last modified."""

    failure_messages: Optional[list[str]] = Field(default=UNSET, alias="failureMessages")
    """A list of strings that specify why the evaluation job failed to create."""


class GetEvaluationJobResponseDict(TypedDict):
    job_name: str
    status: StatusAmazonBedrockEvaluationJobsApiOrStr
    job_arn: str
    job_description: NotRequired[str]
    role_arn: str
    customer_encryption_key_id: NotRequired[str]
    job_type: JobTypeOrStr
    application_type: NotRequired[ApplicationTypeOrStr]
    evaluation_config: EvaluationConfigDict
    inference_config: EvaluationInferenceConfigDict
    output_data_config: EvaluationOutputDataConfigDict
    creation_time: RFC3339DateTime
    last_modified_time: NotRequired[RFC3339DateTime]
    failure_messages: NotRequired[list[str]]
