from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interception_point import InterceptionPointOrStr
from .interceptor_configuration import InterceptorConfiguration, InterceptorConfigurationDict
from .interceptor_input_configuration import InterceptorInputConfiguration, InterceptorInputConfigurationDict


class GatewayInterceptorConfiguration(SdkBaseModel):
    interceptor: InterceptorConfiguration
    """Exactly one member is set."""

    interception_points: list[InterceptionPointOrStr] = Field(alias="interceptionPoints")
    """The supported points of interception. This field specifies which points during the gateway invocation to invoke
    the interceptor"""

    input_configuration: Optional[InterceptorInputConfiguration] = Field(default=UNSET, alias="inputConfiguration")


class GatewayInterceptorConfigurationDict(TypedDict):
    interceptor: InterceptorConfigurationDict
    interception_points: list[InterceptionPointOrStr]
    input_configuration: NotRequired[InterceptorInputConfigurationDict]
