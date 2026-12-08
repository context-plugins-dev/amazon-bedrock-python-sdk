from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceLifecycleConfiguration(SdkBaseModel):
    idle_instance_timeout: Optional[int] = Field(default=UNSET, alias="idleInstanceTimeout")
    """The number of seconds an instance can remain idle before it is stopped. An instance is considered idle when all
    of its agents are idle. The default is 900 seconds (15 minutes)."""

    max_lifetime: Optional[int] = Field(default=UNSET, alias="maxLifetime")
    """The maximum lifetime of an instance, in seconds. When an instance reaches this limit, the service terminates it
    regardless of activity. The default is 28800 seconds (8 hours). The maximum is 1209600 seconds (14 days)."""


class InstanceLifecycleConfigurationDict(TypedDict):
    idle_instance_timeout: NotRequired[int]
    max_lifetime: NotRequired[int]
