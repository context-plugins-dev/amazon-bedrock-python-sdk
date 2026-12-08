from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.customization_type import CustomizationTypeOrStr
from .enums.model_status import ModelStatusOrStr


class CustomModelSummary(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """The Amazon Resource Name (ARN) of the custom model."""

    model_name: str = Field(alias="modelName")
    """The name of the custom model."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """Creation time of the model."""

    base_model_arn: str = Field(alias="baseModelArn")
    """The base model Amazon Resource Name (ARN)."""

    base_model_name: str = Field(alias="baseModelName")
    """The base model name."""

    customization_type: Optional[CustomizationTypeOrStr] = Field(default=UNSET, alias="customizationType")
    """Specifies whether to carry out continued pre-training of a model or whether to fine-tune it. For more
    information, see Custom models."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="ownerAccountId")
    """The unique identifier of the account that owns the model."""

    model_status: Optional[ModelStatusOrStr] = Field(default=UNSET, alias="modelStatus")
    """The current status of the custom model. Possible values include: Creating - The model is being created and
    validated. Active - The model has been successfully created and is ready for use. Failed - The model creation
    process failed."""


class CustomModelSummaryDict(TypedDict):
    model_arn: str
    model_name: str
    creation_time: RFC3339DateTime
    base_model_arn: str
    base_model_name: str
    customization_type: NotRequired[CustomizationTypeOrStr]
    owner_account_id: NotRequired[str]
    model_status: NotRequired[ModelStatusOrStr]
