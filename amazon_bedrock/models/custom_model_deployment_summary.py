from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_model_customization_api import StatusAmazonBedrockModelCustomizationApiOrStr


class CustomModelDeploymentSummary(SdkBaseModel):
    custom_model_deployment_arn: str = Field(alias="customModelDeploymentArn")
    """The Amazon Resource Name (ARN) of the custom model deployment."""

    custom_model_deployment_name: str = Field(alias="customModelDeploymentName")
    """The name of the custom model deployment."""

    model_arn: str = Field(alias="modelArn")
    """The Amazon Resource Name (ARN) of the custom model associated with this deployment."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time when the custom model deployment was created."""

    status: StatusAmazonBedrockModelCustomizationApiOrStr
    """The status of the custom model deployment. Possible values are CREATING, ACTIVE, and FAILED."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The date and time when the custom model deployment was last modified."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """If the deployment status is FAILED, this field contains a message describing the failure reason."""


class CustomModelDeploymentSummaryDict(TypedDict):
    custom_model_deployment_arn: str
    custom_model_deployment_name: str
    model_arn: str
    created_at: RFC3339DateTime
    status: StatusAmazonBedrockModelCustomizationApiOrStr
    last_updated_at: NotRequired[RFC3339DateTime]
    failure_message: NotRequired[str]
