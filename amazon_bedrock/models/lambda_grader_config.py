from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LambdaGraderConfig(SdkBaseModel):
    lambda_arn: str = Field(alias="lambdaArn")
    """ARN of the AWS Lambda function that will evaluate model responses and return reward scores for RFT training."""


class LambdaGraderConfigDict(TypedDict):
    lambda_arn: str
