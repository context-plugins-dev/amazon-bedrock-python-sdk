from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.customization_type_model_customization_job_summary import CustomizationTypeModelCustomizationJobSummaryOrStr
from .enums.status_model_customization_job_summary import StatusModelCustomizationJobSummaryOrStr
from .status_details import StatusDetails, StatusDetailsDict


class ModelCustomizationJobSummary(SdkBaseModel):
    job_arn: str = Field(alias="jobArn")
    """Amazon Resource Name (ARN) of the customization job."""

    base_model_arn: str = Field(alias="baseModelArn")
    """Amazon Resource Name (ARN) of the base model."""

    job_name: str = Field(alias="jobName")
    """Name of the customization job."""

    status: StatusModelCustomizationJobSummaryOrStr
    """Status of the customization job."""

    status_details: Optional[StatusDetails] = Field(default=UNSET, alias="statusDetails")
    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """Time that the customization job was last modified."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """Creation time of the custom model."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """Time that the customization job ended."""

    custom_model_arn: Optional[str] = Field(default=UNSET, alias="customModelArn")
    """Amazon Resource Name (ARN) of the custom model."""

    custom_model_name: Optional[str] = Field(default=UNSET, alias="customModelName")
    """Name of the custom model."""

    customization_type: Optional[CustomizationTypeModelCustomizationJobSummaryOrStr] = Field(
        default=UNSET, alias="customizationType"
    )
    """Specifies whether to carry out continued pre-training of a model or whether to fine-tune it. For more
    information, see Custom models."""


class ModelCustomizationJobSummaryDict(TypedDict):
    job_arn: str
    base_model_arn: str
    job_name: str
    status: StatusModelCustomizationJobSummaryOrStr
    status_details: NotRequired[StatusDetailsDict]
    last_modified_time: NotRequired[RFC3339DateTime]
    creation_time: RFC3339DateTime
    end_time: NotRequired[RFC3339DateTime]
    custom_model_arn: NotRequired[str]
    custom_model_name: NotRequired[str]
    customization_type: NotRequired[CustomizationTypeModelCustomizationJobSummaryOrStr]
