from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fallback_triggers import FallbackTriggers, FallbackTriggersDict


class FallbackTarget(SdkBaseModel):
    target_name: str = Field(alias="targetName")
    """The name of the gateway target to fall back to. The target must be an inference target."""

    model: Optional[str] = UNSET
    """The model ID to send to this fallback target. If you don't specify a model, the gateway sends the model from the
    original request."""

    trigger_on: Optional[FallbackTriggers] = Field(default=UNSET, alias="triggerOn")
    first_byte_timeout_milliseconds: Optional[int] = Field(default=UNSET, alias="firstByteTimeoutMilliseconds")
    """The maximum time, in milliseconds, from sending the request to this target until the first byte of the response
    body arrives. This setting isn't inherited from the route. If you don't specify a value, no timeout is enforced."""


class FallbackTargetDict(TypedDict):
    target_name: str
    model: NotRequired[str]
    trigger_on: NotRequired[FallbackTriggersDict]
    first_byte_timeout_milliseconds: NotRequired[int]
