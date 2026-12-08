from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LambdaInterceptorConfiguration(SdkBaseModel):
    arn: str
    """The arn of the lambda function to be invoked for the interceptor."""


class LambdaInterceptorConfigurationDict(TypedDict):
    arn: str
