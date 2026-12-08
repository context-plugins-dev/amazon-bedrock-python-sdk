from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TransformationLambdaConfiguration(SdkBaseModel):
    lambda_arn: str = Field(alias="lambdaArn")
    """The function's ARN identifier."""


class TransformationLambdaConfigurationDict(TypedDict):
    lambda_arn: str
