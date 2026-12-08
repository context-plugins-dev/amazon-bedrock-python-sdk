from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LambdaFunctionFlowNodeConfiguration(SdkBaseModel):
    lambda_arn: str = Field(alias="lambdaArn")
    """The Amazon Resource Name (ARN) of the Lambda function to invoke."""


class LambdaFunctionFlowNodeConfigurationDict(TypedDict):
    lambda_arn: str
