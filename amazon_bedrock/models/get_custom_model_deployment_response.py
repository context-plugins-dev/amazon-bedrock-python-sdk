from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .custom_model_deployment_update_details import (
    CustomModelDeploymentUpdateDetails,
    CustomModelDeploymentUpdateDetailsDict,
)
from .enums.status_get_custom_model_deployment_response import StatusGetCustomModelDeploymentResponseOrStr


class GetCustomModelDeploymentResponse(SdkBaseModel):
    custom_model_deployment_arn: str = Field(alias="customModelDeploymentArn")
    """The Amazon Resource Name (ARN) of the custom model deployment."""

    model_deployment_name: str = Field(alias="modelDeploymentName")
    """The name of the custom model deployment."""

    model_arn: str = Field(alias="modelArn")
    """The Amazon Resource Name (ARN) of the custom model associated with this deployment."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time when the custom model deployment was created."""

    status: StatusGetCustomModelDeploymentResponseOrStr
    """The status of the custom model deployment. Possible values are: CREATING - The deployment is being set up and
    prepared for inference. ACTIVE - The deployment is ready and available for inference requests. FAILED - The
    deployment failed to be created or became unavailable."""

    description: Optional[str] = UNSET
    """The description of the custom model deployment."""

    update_details: Optional[CustomModelDeploymentUpdateDetails] = Field(default=UNSET, alias="updateDetails")
    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """If the deployment status is FAILED, this field contains a message describing the failure reason."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The date and time when the custom model deployment was last updated."""


class GetCustomModelDeploymentResponseDict(TypedDict):
    custom_model_deployment_arn: str
    model_deployment_name: str
    model_arn: str
    created_at: RFC3339DateTime
    status: StatusGetCustomModelDeploymentResponseOrStr
    description: NotRequired[str]
    update_details: NotRequired[CustomModelDeploymentUpdateDetailsDict]
    failure_message: NotRequired[str]
    last_updated_at: NotRequired[RFC3339DateTime]
