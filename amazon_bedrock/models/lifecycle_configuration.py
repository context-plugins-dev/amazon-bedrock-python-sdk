from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LifecycleConfiguration(SdkBaseModel):
    idle_runtime_session_timeout: Optional[int] = Field(default=UNSET, alias="idleRuntimeSessionTimeout")
    """Timeout in seconds for idle runtime sessions. When a session remains idle for this duration, it will be
    automatically terminated. Default: 900 seconds (15 minutes)."""

    max_lifetime: Optional[int] = Field(default=UNSET, alias="maxLifetime")
    """Maximum lifetime for the instance in seconds. Once reached, instances will be automatically terminated and
    replaced. Default: 28800 seconds (8 hours)."""


class LifecycleConfigurationDict(TypedDict):
    idle_runtime_session_timeout: NotRequired[int]
    max_lifetime: NotRequired[int]
