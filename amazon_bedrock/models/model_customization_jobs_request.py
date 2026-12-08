from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customization_config import CustomizationConfig, CustomizationConfigDict
from .enums.customization_type_model_customization_jobs_request import (
    CustomizationTypeModelCustomizationJobsRequestOrStr,
)
from .output_data_config import OutputDataConfig, OutputDataConfigDict
from .tag_model import TagModel, TagModelDict
from .training_data_config import TrainingDataConfig, TrainingDataConfigDict
from .validation_data_config import ValidationDataConfig, ValidationDataConfigDict
from .vpc_config import VpcConfig, VpcConfigDict


class ModelCustomizationJobsRequest(SdkBaseModel):
    job_name: str = Field(alias="jobName")
    """A name for the fine-tuning job."""

    custom_model_name: str = Field(alias="customModelName")
    """A name for the resulting custom model."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of an IAM service role that Amazon Bedrock can assume to perform tasks on your
    behalf. For example, during model training, Amazon Bedrock needs your permission to read input data from an S3
    bucket, write model artifacts to an S3 bucket. To pass this role to Amazon Bedrock, the caller of this API must have
    the iam:PassRole permission."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    base_model_identifier: str = Field(alias="baseModelIdentifier")
    """Name of the base model."""

    customization_type: Optional[CustomizationTypeModelCustomizationJobsRequestOrStr] = Field(
        default=UNSET, alias="customizationType"
    )
    """The customization type."""

    custom_model_kms_key_id: Optional[str] = Field(default=UNSET, alias="customModelKmsKeyId")
    """The custom model is encrypted at rest using this key."""

    job_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="jobTags")
    """Tags to attach to the job."""

    custom_model_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="customModelTags")
    """Tags to attach to the resulting custom model."""

    training_data_config: TrainingDataConfig = Field(alias="trainingDataConfig")
    validation_data_config: Optional[ValidationDataConfig] = Field(default=UNSET, alias="validationDataConfig")
    output_data_config: OutputDataConfig = Field(alias="outputDataConfig")
    hyper_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="hyperParameters")
    """Parameters related to tuning the model. For details on the format for different models, see Custom model
    hyperparameters."""

    vpc_config: Optional[VpcConfig] = Field(default=UNSET, alias="vpcConfig")
    customization_config: Optional[CustomizationConfig] = Field(default=UNSET, alias="customizationConfig")
    """Exactly one member is set."""


class ModelCustomizationJobsRequestDict(TypedDict):
    job_name: str
    custom_model_name: str
    role_arn: str
    client_request_token: NotRequired[str]
    base_model_identifier: str
    customization_type: NotRequired[CustomizationTypeModelCustomizationJobsRequestOrStr]
    custom_model_kms_key_id: NotRequired[str]
    job_tags: NotRequired[list[TagModelDict]]
    custom_model_tags: NotRequired[list[TagModelDict]]
    training_data_config: TrainingDataConfigDict
    validation_data_config: NotRequired[ValidationDataConfigDict]
    output_data_config: OutputDataConfigDict
    hyper_parameters: NotRequired[dict[str, str]]
    vpc_config: NotRequired[VpcConfigDict]
    customization_config: NotRequired[CustomizationConfigDict]
