from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_model_copy_jobs_api import StatusAmazonBedrockModelCopyJobsApiOrStr
from .tag_model import TagModel, TagModelDict


class ModelCopyJobSummary(SdkBaseModel):
    job_arn: str = Field(alias="jobArn")
    """The Amazon Resoource Name (ARN) of the model copy job."""

    status: StatusAmazonBedrockModelCopyJobsApiOrStr
    """The status of the model copy job."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time that the model copy job was created."""

    target_model_arn: str = Field(alias="targetModelArn")
    """The Amazon Resource Name (ARN) of the copied model."""

    target_model_name: Optional[str] = Field(default=UNSET, alias="targetModelName")
    """The name of the copied model."""

    source_account_id: str = Field(alias="sourceAccountId")
    """The unique identifier of the account that the model being copied originated from."""

    source_model_arn: str = Field(alias="sourceModelArn")
    """The Amazon Resource Name (ARN) of the original model being copied."""

    target_model_kms_key_arn: Optional[str] = Field(default=UNSET, alias="targetModelKmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the copied model."""

    target_model_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="targetModelTags")
    """Tags associated with the copied model."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """If a model fails to be copied, a message describing why the job failed is included here."""

    source_model_name: Optional[str] = Field(default=UNSET, alias="sourceModelName")
    """The name of the original model being copied."""


class ModelCopyJobSummaryDict(TypedDict):
    job_arn: str
    status: StatusAmazonBedrockModelCopyJobsApiOrStr
    creation_time: RFC3339DateTime
    target_model_arn: str
    target_model_name: NotRequired[str]
    source_account_id: str
    source_model_arn: str
    target_model_kms_key_arn: NotRequired[str]
    target_model_tags: NotRequired[list[TagModelDict]]
    failure_message: NotRequired[str]
    source_model_name: NotRequired[str]
