from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LambdaTransformConfiguration(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the Lambda function. This function is invoked by the gateway to transform
    data."""


class LambdaTransformConfigurationDict(TypedDict):
    arn: NotRequired[str]
