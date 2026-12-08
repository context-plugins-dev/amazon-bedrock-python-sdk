from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .custom_model_units import CustomModelUnits, CustomModelUnitsDict
from .model_data_source import ModelDataSource, ModelDataSourceDict


class GetImportedModelResponse(SdkBaseModel):
    model_arn: Optional[str] = Field(default=UNSET, alias="modelArn")
    """The Amazon Resource Name (ARN) associated with this imported model."""

    model_name: Optional[str] = Field(default=UNSET, alias="modelName")
    """The name of the imported model."""

    job_name: Optional[str] = Field(default=UNSET, alias="jobName")
    """Job name associated with the imported model."""

    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    """Job Amazon Resource Name (ARN) associated with the imported model."""

    model_data_source: Optional[ModelDataSource] = Field(default=UNSET, alias="modelDataSource")
    """Exactly one member is set."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """Creation time of the imported model."""

    model_architecture: Optional[str] = Field(default=UNSET, alias="modelArchitecture")
    """The architecture of the imported model."""

    model_kms_key_arn: Optional[str] = Field(default=UNSET, alias="modelKmsKeyArn")
    """The imported model is encrypted at rest using this key."""

    instruct_supported: Optional[bool] = Field(default=UNSET, alias="instructSupported")
    """Specifies if the imported model supports converse."""

    custom_model_units: Optional[CustomModelUnits] = Field(default=UNSET, alias="customModelUnits")


class GetImportedModelResponseDict(TypedDict):
    model_arn: NotRequired[str]
    model_name: NotRequired[str]
    job_name: NotRequired[str]
    job_arn: NotRequired[str]
    model_data_source: NotRequired[ModelDataSourceDict]
    creation_time: NotRequired[RFC3339DateTime]
    model_architecture: NotRequired[str]
    model_kms_key_arn: NotRequired[str]
    instruct_supported: NotRequired[bool]
    custom_model_units: NotRequired[CustomModelUnitsDict]
