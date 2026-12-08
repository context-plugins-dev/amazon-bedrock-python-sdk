from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateCustomModelDeploymentResponse(SdkBaseModel):
    custom_model_deployment_arn: str = Field(alias="customModelDeploymentArn")
    """ARN of the custom model deployment being updated."""


class UpdateCustomModelDeploymentResponseDict(TypedDict):
    custom_model_deployment_arn: str
