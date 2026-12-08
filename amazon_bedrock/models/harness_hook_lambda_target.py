from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.failure_mode_amazon_bedrock_harnesses_api import FailureModeAmazonBedrockHarnessesApiOrStr


class HarnessHookLambdaTarget(SdkBaseModel):
    arn: str
    """The ARN of the Lambda function to invoke."""

    timeout_seconds: Optional[int] = Field(default=UNSET, alias="timeoutSeconds")
    """The maximum number of seconds to wait for the Lambda function response. The default is 60 seconds."""

    failure_mode: Optional[FailureModeAmazonBedrockHarnessesApiOrStr] = Field(default=UNSET, alias="failureMode")
    """The behavior when the Lambda function times out, returns an error, or returns an invalid response. The default is
    DENY."""


class HarnessHookLambdaTargetDict(TypedDict):
    arn: str
    timeout_seconds: NotRequired[int]
    failure_mode: NotRequired[FailureModeAmazonBedrockHarnessesApiOrStr]
