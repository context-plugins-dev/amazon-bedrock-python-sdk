from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .customization_config import CustomizationConfig, CustomizationConfigDict
from .enums.customization_type_get_custom_model_response import CustomizationTypeGetCustomModelResponseOrStr
from .enums.model_status_get_custom_model_response import ModelStatusGetCustomModelResponseOrStr
from .output_data_config import OutputDataConfig, OutputDataConfigDict
from .training_data_config import TrainingDataConfig, TrainingDataConfigDict
from .training_metrics import TrainingMetrics, TrainingMetricsDict
from .validation_data_config import ValidationDataConfig, ValidationDataConfigDict
from .validator_metric import ValidatorMetric, ValidatorMetricDict


class GetCustomModelResponse(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """Amazon Resource Name (ARN) associated with this model."""

    model_name: str = Field(alias="modelName")
    """Model name associated with this model."""

    job_name: Optional[str] = Field(default=UNSET, alias="jobName")
    """Job name associated with this model."""

    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    """Job Amazon Resource Name (ARN) associated with this model. For models that you create with the CreateCustomModel
    API operation, this is NULL."""

    base_model_arn: Optional[str] = Field(default=UNSET, alias="baseModelArn")
    """Amazon Resource Name (ARN) of the base model."""

    customization_type: Optional[CustomizationTypeGetCustomModelResponseOrStr] = Field(
        default=UNSET, alias="customizationType"
    )
    """The type of model customization."""

    model_kms_key_arn: Optional[str] = Field(default=UNSET, alias="modelKmsKeyArn")
    """The custom model is encrypted at rest using this key."""

    hyper_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="hyperParameters")
    """Hyperparameter values associated with this model. For details on the format for different models, see Custom
    model hyperparameters."""

    training_data_config: Optional[TrainingDataConfig] = Field(default=UNSET, alias="trainingDataConfig")
    validation_data_config: Optional[ValidationDataConfig] = Field(default=UNSET, alias="validationDataConfig")
    output_data_config: Optional[OutputDataConfig] = Field(default=UNSET, alias="outputDataConfig")
    training_metrics: Optional[TrainingMetrics] = Field(default=UNSET, alias="trainingMetrics")
    validation_metrics: Optional[list[ValidatorMetric]] = Field(default=UNSET, alias="validationMetrics")
    """The validation metrics from the job creation."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """Creation time of the model."""

    customization_config: Optional[CustomizationConfig] = Field(default=UNSET, alias="customizationConfig")
    """Exactly one member is set."""

    model_status: Optional[ModelStatusGetCustomModelResponseOrStr] = Field(default=UNSET, alias="modelStatus")
    """The current status of the custom model. Possible values include: Creating - The model is being created and
    validated. Active - The model has been successfully created and is ready for use. Failed - The model creation
    process failed. Check the failureMessage field for details."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """A failure message for any issues that occurred when creating the custom model. This is included for only a failed
    CreateCustomModel operation."""


class GetCustomModelResponseDict(TypedDict):
    model_arn: str
    model_name: str
    job_name: NotRequired[str]
    job_arn: NotRequired[str]
    base_model_arn: NotRequired[str]
    customization_type: NotRequired[CustomizationTypeGetCustomModelResponseOrStr]
    model_kms_key_arn: NotRequired[str]
    hyper_parameters: NotRequired[dict[str, str]]
    training_data_config: NotRequired[TrainingDataConfigDict]
    validation_data_config: NotRequired[ValidationDataConfigDict]
    output_data_config: NotRequired[OutputDataConfigDict]
    training_metrics: NotRequired[TrainingMetricsDict]
    validation_metrics: NotRequired[list[ValidatorMetricDict]]
    creation_time: RFC3339DateTime
    customization_config: NotRequired[CustomizationConfigDict]
    model_status: NotRequired[ModelStatusGetCustomModelResponseOrStr]
    failure_message: NotRequired[str]
