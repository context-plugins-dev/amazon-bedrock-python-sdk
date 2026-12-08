from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .interceptor_payload_filter import InterceptorPayloadFilter, InterceptorPayloadFilterDict


class InterceptorInputConfiguration(SdkBaseModel):
    pass_request_headers: bool = Field(alias="passRequestHeaders")
    """Indicates whether to pass request headers as input into the interceptor. When set to true, request headers will
    be passed."""

    payload_filter: Optional[InterceptorPayloadFilter] = Field(default=UNSET, alias="payloadFilter")


class InterceptorInputConfigurationDict(TypedDict):
    pass_request_headers: bool
    payload_filter: NotRequired[InterceptorPayloadFilterDict]
