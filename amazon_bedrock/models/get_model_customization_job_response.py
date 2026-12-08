from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .customization_config import CustomizationConfig, CustomizationConfigDict
from .enums.customization_type_get_custom_model_response import CustomizationTypeGetCustomModelResponseOrStr
from .enums.status_get_model_customization_job_response import StatusGetModelCustomizationJobResponseOrStr
from .output_data_config import OutputDataConfig, OutputDataConfigDict
from .status_details import StatusDetails, StatusDetailsDict
from .training_data_config import TrainingDataConfig, TrainingDataConfigDict
from .training_metrics import TrainingMetrics, TrainingMetricsDict
from .validation_data_config import ValidationDataConfig, ValidationDataConfigDict
from .validator_metric import ValidatorMetric, ValidatorMetricDict
from .vpc_config import VpcConfig, VpcConfigDict


class GetModelCustomizationJobResponse(SdkBaseModel):
    job_arn: str = Field(alias="jobArn")
    """The Amazon Resource Name (ARN) of the customization job."""

    job_name: str = Field(alias="jobName")
    """The name of the customization job."""

    output_model_name: str = Field(alias="outputModelName")
    """The name of the output model."""

    output_model_arn: Optional[str] = Field(default=UNSET, alias="outputModelArn")
    """The Amazon Resource Name (ARN) of the output model."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """The token that you specified in the CreateCustomizationJob request."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role."""

    status: Optional[StatusGetModelCustomizationJobResponseOrStr] = UNSET
    """The status of the job. A successful job transitions from in-progress to completed when the output model is ready
    to use. If the job failed, the failure message contains information about why the job failed."""

    status_details: Optional[StatusDetails] = Field(default=UNSET, alias="statusDetails")
    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """Information about why the job failed."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """Time that the resource was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """Time that the resource was last modified."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """Time that the resource transitioned to terminal state."""

    base_model_arn: str = Field(alias="baseModelArn")
    """Amazon Resource Name (ARN) of the base model."""

    hyper_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="hyperParameters")
    """The hyperparameter values for the job. For details on the format for different models, see Custom model
    hyperparameters."""

    training_data_config: TrainingDataConfig = Field(alias="trainingDataConfig")
    validation_data_config: ValidationDataConfig = Field(alias="validationDataConfig")
    output_data_config: OutputDataConfig = Field(alias="outputDataConfig")
    customization_type: Optional[CustomizationTypeGetCustomModelResponseOrStr] = Field(
        default=UNSET, alias="customizationType"
    )
    """The type of model customization."""

    output_model_kms_key_arn: Optional[str] = Field(default=UNSET, alias="outputModelKmsKeyArn")
    """The custom model is encrypted at rest using this key."""

    training_metrics: Optional[TrainingMetrics] = Field(default=UNSET, alias="trainingMetrics")
    validation_metrics: Optional[list[ValidatorMetric]] = Field(default=UNSET, alias="validationMetrics")
    """The loss metric for each validator that you provided in the createjob request."""

    vpc_config: Optional[VpcConfig] = Field(default=UNSET, alias="vpcConfig")
    customization_config: Optional[CustomizationConfig] = Field(default=UNSET, alias="customizationConfig")
    """Exactly one member is set."""


class GetModelCustomizationJobResponseDict(TypedDict):
    job_arn: str
    job_name: str
    output_model_name: str
    output_model_arn: NotRequired[str]
    client_request_token: NotRequired[str]
    role_arn: str
    status: NotRequired[StatusGetModelCustomizationJobResponseOrStr]
    status_details: NotRequired[StatusDetailsDict]
    failure_message: NotRequired[str]
    creation_time: RFC3339DateTime
    last_modified_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    base_model_arn: str
    hyper_parameters: NotRequired[dict[str, str]]
    training_data_config: TrainingDataConfigDict
    validation_data_config: ValidationDataConfigDict
    output_data_config: OutputDataConfigDict
    customization_type: NotRequired[CustomizationTypeGetCustomModelResponseOrStr]
    output_model_kms_key_arn: NotRequired[str]
    training_metrics: NotRequired[TrainingMetricsDict]
    validation_metrics: NotRequired[list[ValidatorMetricDict]]
    vpc_config: NotRequired[VpcConfigDict]
    customization_config: NotRequired[CustomizationConfigDict]
