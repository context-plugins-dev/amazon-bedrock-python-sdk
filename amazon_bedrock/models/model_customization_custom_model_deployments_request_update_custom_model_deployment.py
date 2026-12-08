from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeployment(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """ARN of the new custom model to deploy. This replaces the currently deployed model."""


class ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeploymentDict(TypedDict):
    model_arn: str
