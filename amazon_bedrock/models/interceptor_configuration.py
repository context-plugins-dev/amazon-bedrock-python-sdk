from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lambda_interceptor_configuration import LambdaInterceptorConfiguration, LambdaInterceptorConfigurationDict


class InterceptorConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    lambda_: Optional[LambdaInterceptorConfiguration] = Field(default=UNSET, alias="lambda")


class InterceptorConfigurationDict(TypedDict):
    lambda_: NotRequired[LambdaInterceptorConfigurationDict]
