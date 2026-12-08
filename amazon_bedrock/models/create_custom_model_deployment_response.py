from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateCustomModelDeploymentResponse(SdkBaseModel):
    custom_model_deployment_arn: str = Field(alias="customModelDeploymentArn")
    """The Amazon Resource Name (ARN) of the custom model deployment. Use this ARN as the modelId parameter when
    invoking the model with the InvokeModel or Converse operations."""


class CreateCustomModelDeploymentResponseDict(TypedDict):
    custom_model_deployment_arn: str
