from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .circuit_breaker_configuration import CircuitBreakerConfiguration, CircuitBreakerConfigurationDict
from .fallback_target import FallbackTarget, FallbackTargetDict
from .fallback_triggers import FallbackTriggers, FallbackTriggersDict


class Fallback(SdkBaseModel):
    trigger_on: Optional[FallbackTriggers] = Field(default=UNSET, alias="triggerOn")
    first_byte_timeout_milliseconds: Optional[int] = Field(default=UNSET, alias="firstByteTimeoutMilliseconds")
    """The maximum time, in milliseconds, from sending the request to the route's target until the first byte of the
    response body arrives. If the time expires, the gateway abandons the request and treats it as a FIRST_BYTE_TIMEOUT
    error. If you don't specify a value, no timeout is enforced."""

    circuit_breaker: Optional[CircuitBreakerConfiguration] = Field(default=UNSET, alias="circuitBreaker")
    target_fallback: list[FallbackTarget] = Field(alias="targetFallback")
    """The ordered list of fallback targets. The gateway tries each target in order until a response doesn't match that
    target's triggers, and returns that response to the caller. If every target fails, the gateway returns the last
    response. You can specify up to two fallback targets. Each combination of target and model, including the route's
    target, can appear only once."""


class FallbackDict(TypedDict):
    trigger_on: NotRequired[FallbackTriggersDict]
    first_byte_timeout_milliseconds: NotRequired[int]
    circuit_breaker: NotRequired[CircuitBreakerConfigurationDict]
    target_fallback: list[FallbackTargetDict]
