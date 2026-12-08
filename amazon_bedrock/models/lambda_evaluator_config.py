from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LambdaEvaluatorConfig(SdkBaseModel):
    lambda_arn: str = Field(alias="lambdaArn")
    """The Amazon Resource Name (ARN) of the Lambda function that implements the evaluation logic."""

    lambda_timeout_in_seconds: Optional[int] = Field(default=UNSET, alias="lambdaTimeoutInSeconds")
    """The timeout in seconds for the Lambda function invocation. Defaults to 60. Must be between 1 and 300."""


class LambdaEvaluatorConfigDict(TypedDict):
    lambda_arn: str
    lambda_timeout_in_seconds: NotRequired[int]
